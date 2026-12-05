#!/usr/bin/env python3
"""Trim the Ovis checkout in the image to what the add-on can load at runtime (build time only, stdlib only).

Run once by the Dockerfile after the Vite build and the production install, in the same RUN, so the layer only holds
the result. The method is a reachability proof, not a guess:

1. Bundle every entry point Ovis can start (the server, the `main.ts` dispatcher and everything it imports lazily, the
   file worker, the PTY sidecar, the plugin CLI) with `bun build --metafile`. The metafile lists the source files those
   entries emit; they are the only src/ files that survive.
2. Delete what is provably unused: tests, fixtures and fakes, the dev-only regression/demo scripts that nothing refers
   to, src/ files outside the metafile, and every node_modules package that no remaining source names as an import
   (plus the dependencies of the packages that stay). The package scan is textual on purpose: the bundler's metafile
   leaves out modules whose exports are unused, although they still have to resolve.
3. Bundle the same entries again. Any missing import fails the build, and the emitted file set must be unchanged.

Not covered by the import graph: files that are opened by path at runtime. The only ones are the built `dist/` (kept),
`package.json`/`CHANGELOG.md`/`release-summaries.json` (kept) and the helper scripts the updater starts by path (all
non-test scripts outside the dev patterns below are kept). The scenario `ovis` of internal/verify-coding-assistants.sh
starts the real server on the result.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ENTRIES = [
    "server/index.ts",
    "server/main.ts",
    "server/file-worker.ts",
    "scripts/pty-sidecar.ts",
    "scripts/plugin.ts",
]
# Directories whose sources are scanned: tests/fixtures/fakes are removed, the rest is kept.
CODE_DIRS = ["server", "shared", "scripts", "integrations"]
TEST_RE = re.compile(r"(\.test\.|\.test-helpers\.|\.fake\.|test-fixture|/fixtures/|/fixtures-input-rows/)")
# Dev-only scripts of the Ovis repository (Playwright regression runs, demos, QA drivers).
DEV_SCRIPT_RE = re.compile(r"(regression|demo|-qa\.ts$|^ui-)")
# Top-level directories that serve development, CI, docs or other products of the repository.
DROP_TOP = ["relay", "telemetry", "changelog.d", ".claude", ".github", ".coderabbit.yaml"]
SOURCE_SUFFIXES = (".ts", ".tsx", ".mjs", ".js", ".json", ".sh")


def closure(root: Path) -> set[str]:
    out = Path("/tmp/ovis-closure")
    meta = Path("/tmp/ovis-closure.json")
    shutil.rmtree(out, ignore_errors=True)
    cmd = ["bun", "build", *ENTRIES, "--target=bun", f"--outdir={out}", f"--metafile={meta}"]
    result = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"ovis-prune: bun build failed:\n{result.stdout}\n{result.stderr}")
    inputs = set(json.loads(meta.read_text())["inputs"])
    shutil.rmtree(out, ignore_errors=True)
    meta.unlink()
    return inputs


IMPORT_RE = re.compile(r"""(?:from|import|require)\s*\(?\s*["']([^."'/][^"']*)["']""")


def package_name(specifier: str) -> str:
    parts = specifier.split("/")
    return "/".join(parts[:2]) if specifier.startswith("@") else parts[0]


def needed_packages(root: Path, sources: list[Path]) -> set[str]:
    """Packages named by `sources`, with the dependencies of every package that is kept (transitively)."""
    installed = {
        f"{e.name}/{m.name}" if e.name.startswith("@") else e.name
        for e in (root / "node_modules").iterdir()
        if not e.name.startswith(".")
        for m in (e.iterdir() if e.name.startswith("@") else [e])
    }
    wanted = {package_name(m) for p in sources for m in IMPORT_RE.findall(p.read_text(errors="ignore"))} & installed
    todo = list(wanted)
    while todo:
        manifest = root / "node_modules" / todo.pop() / "package.json"
        if not manifest.is_file():
            continue
        meta = json.loads(manifest.read_text())
        for key in ("dependencies", "optionalDependencies", "peerDependencies"):
            for dep in meta.get(key, {}):
                if dep in installed and dep not in wanted:
                    wanted.add(dep)
                    todo.append(dep)
    return wanted


def remove(path: Path) -> int:
    size = path.stat().st_size if path.is_file() else 0
    path.unlink()
    return size


def prune_empty_dirs(base: Path) -> None:
    for dirpath, dirnames, filenames in os.walk(base, topdown=False):
        if not dirnames and not filenames and Path(dirpath) != base:
            Path(dirpath).rmdir()


def main() -> None:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "/opt/ovis")
    before = closure(root)
    print(f"ovis-prune: the entries emit {len(before)} files")

    freed = 0
    # Tests, fixtures and fakes in the code directories, unless something reachable imports them.
    for d in CODE_DIRS:
        for path in sorted((root / d).rglob("*")):
            if path.is_file() and TEST_RE.search("/" + path.relative_to(root).as_posix()):
                if path.relative_to(root).as_posix() not in before:
                    freed += remove(path)
    kept = [
        p for d in ("server", "shared", "integrations") for p in sorted((root / d).rglob("*"))
        if p.is_file() and p.suffix in SOURCE_SUFFIXES
    ]
    blob = "\n".join(p.read_text(errors="ignore") for p in kept)

    # Dev-only scripts: only when nothing in the server, shared or integrations code names them.
    for path in sorted((root / "scripts").rglob("*")):
        rel = path.relative_to(root).as_posix()
        if path.is_file() and rel not in before and DEV_SCRIPT_RE.search(path.name) and path.name not in blob:
            freed += remove(path)

    # Source of the browser UI: only what the entries emit stays (the plugin CLI imports a few files); dist/ holds
    # the built UI.
    for path in sorted((root / "src").rglob("*")):
        if path.is_file() and path.relative_to(root).as_posix() not in before:
            freed += remove(path)
    for d in (*CODE_DIRS, "src"):
        prune_empty_dirs(root / d)

    # node_modules: keep what the remaining sources import (flat layout; scoped packages are handled per member).
    remaining = [
        p for d in (*CODE_DIRS, "src") for p in sorted((root / d).rglob("*"))
        if p.is_file() and p.suffix in SOURCE_SUFFIXES
    ]
    keep_pkgs = needed_packages(root, remaining)
    nm = root / "node_modules"
    for entry in sorted(nm.iterdir()):
        if entry.name.startswith("@"):
            for member in sorted(entry.iterdir()):
                if f"{entry.name}/{member.name}" not in keep_pkgs:
                    shutil.rmtree(member)
        elif entry.name not in keep_pkgs:
            shutil.rmtree(entry) if entry.is_dir() else entry.unlink()
    prune_empty_dirs(nm)
    print(f"ovis-prune: {len(keep_pkgs)} packages stay in node_modules: {', '.join(sorted(keep_pkgs))}")

    for name in DROP_TOP:
        target = root / name
        if target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()

    after = closure(root)
    if after != before:
        sys.exit(f"ovis-prune: the emitted file set changed after pruning: {sorted(before ^ after)[:10]}")
    for required in ("dist/index.html", "server/index.ts", "package.json"):
        if not (root / required).is_file():
            sys.exit(f"ovis-prune: {required} is missing")
    print(f"ovis-prune: done, emitted set unchanged ({len(after)} files)")


if __name__ == "__main__":
    main()
