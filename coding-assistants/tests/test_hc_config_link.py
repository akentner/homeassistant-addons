"""run.sh must route /root/.config/herdr-core to /data so hc config.toml and templates survive a restart."""

from pathlib import Path
import subprocess
import tempfile
import unittest

RUN_SH = Path(__file__).resolve().parents[1] / "run.sh"
START = "mkdir -p /data/.config/herdr-core\n"
END = "ln -sfn /data/.config/herdr-core /root/.config/herdr-core\n"


def link_block() -> str:
    text = RUN_SH.read_text()
    return text[text.index(START):text.index(END) + len(END)]


class HcConfigLinkTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "root").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def run_block(self):
        script = "bashio::log.warning() { :; }\n" + link_block().replace("/root/", f"{self.root}/root/").replace(
            "/data/", f"{self.root}/data/"
        )
        return subprocess.run(["bash", "-c", script], capture_output=True, text=True)

    def test_block_is_present_in_run_sh(self):
        self.assertIn(START, RUN_SH.read_text())

    def test_missing_config_becomes_private_symlink(self):
        result = self.run_block()
        self.assertEqual(result.returncode, 0, result.stderr)
        link = self.root / "root/.config/herdr-core"
        self.assertTrue(link.is_symlink())
        self.assertEqual(link.resolve(), (self.root / "data/.config/herdr-core").resolve())
        self.assertEqual((self.root / "data/.config/herdr-core").stat().st_mode & 0o777, 0o700)

    def test_real_directory_is_merged_without_overwriting(self):
        src = self.root / "root/.config/herdr-core"
        (src / "templates").mkdir(parents=True)
        (src / "config.toml").write_text("new")
        (src / "templates/t.md").write_text("tpl")
        (self.root / "data/.config/herdr-core").mkdir(parents=True)
        (self.root / "data/.config/herdr-core/config.toml").write_text("old")
        result = self.run_block()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(src.is_symlink())
        self.assertEqual((self.root / "data/.config/herdr-core/config.toml").read_text(), "old")
        self.assertEqual((self.root / "data/.config/herdr-core/templates/t.md").read_text(), "tpl")
        self.assertEqual((self.root / "data/.config/herdr-core").stat().st_mode & 0o777, 0o700)

    def test_second_run_keeps_symlink_and_content(self):
        self.run_block()
        (self.root / "data/.config/herdr-core/config.toml").write_text("keep")
        result = self.run_block()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.root / "root/.config/herdr-core").is_symlink())
        self.assertEqual((self.root / "root/.config/herdr-core/config.toml").read_text(), "keep")


if __name__ == "__main__":
    unittest.main()
