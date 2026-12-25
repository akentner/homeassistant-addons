# Changelog

All notable changes to the **Secrets Sync** add-on are documented in this file. The add-on is our own code with no
upstream project, so every entry is add-on specific.

## [0.8.0.1] - 2026-12-25

### Fixed

- `sops.file` and `sops.flatten_separator` are optional in the options schema. 0.8.0.0 refused to save a `sops` block
  for the gateway source without them ("Missing option 'file' in sops"), although that source does not use a file. Both
  fall back to their defaults (`/config/secrets.sops.yaml`, `_`) as before; existing options are unchanged.

### Changed

- Documentation: the smallest `sops` block for the gateway source, and two checks before the first sync (only the
  providers that should deliver, no gateway name that `synthetic_keys` builds).

## [0.8.0.0] - 2026-12-24

### Added

- SOPS source `gateway`: with `sops.source: gateway` the add-on fetches the rendered secrets from a sops-gateway over
  https (`sops.gateway_url`, `sops.gateway_token`) and decrypts nothing itself. No age key and no SOPS file are needed
  on the host for this source. The token travels in the `Authorization` header only; redirects are refused and no proxy
  is used. The change check compares the `ETag` of a `HEAD` request. See "Gateway source" in the documentation for the
  rules, the error codes and the effect on the gateway's audit log.

### Changed

- The `sops` and `bw` child processes no longer inherit `SS_GATEWAY_*` variables.

## [0.7.6.6] - 2026-12-06

### Changed

- The add-on version is now written `X.Y.Z.NN` instead of with a dash counter. This release continues the counter
  (`0.7.6-5` → `0.7.6.6`), so Home Assistant can order versions and its update entity switches on when an update is
  available. No functional change.

## [0.7.6-5] - 2026-11-28

### Fixed

- The add-on folder was mapped in the short form `addon_config:rw`, which does not mount it at `/addon_config`. The SOPS
  provider therefore never found `/addon_config/age.key` and stopped with `sops_key_missing`; the same applied to
  `deploy_key` and `known_hosts` of the SOPS git source. The map now uses the long form `type: app_config` with
  `path: /addon_config`. A contract test pins the mount.
- Second cause: the map also contained the legacy type `config:rw`. While it is present the Supervisor ignores the
  add-on config mapping entirely, so `/addon_config` was never mounted at all. `config` is replaced by
  `homeassistant_config` with `path: /config`, so `/config/secrets.yaml` stays where it was.
- The other configs are mapped as `type: all_app_configs` (read-only, `path: /addon_configs`). The contract test rejects
  the legacy names `addon_config`, `all_addon_configs`, `addons` and `config`.
- Requires Supervisor >= 2026.07.1.

## [0.7.6-4] - 2026-11-26

### Changed

- Bitwarden CLI updated from 2026.10.0 to 2026.11.1

## [0.7.6-3] - 2026-11-25

### Fixed

- The options schema now declares the optional `sops.source`, `sops.git_*` and `sops.age_key_file` keys, so saving the
  configuration no longer fails for these options in the Supervisor

### Changed

- The `sops.git_*` defaults are no longer written into the options. An unset git source is now absent instead of an
  empty string; the app applies the same defaults as before (`main`, `secrets.sops.yaml`, `x-access-token`)

## [0.7.6-2] - 2026-11-24

### Added

- Support for aarch64 hosts: `aarch64` is now listed in `arch` and `build.yaml` builds the image from
  `aarch64-base:3.24`. Behaviour is unchanged on amd64

## [0.7.6-1] - 2026-11-18

### Changed

- Use admin-ui lib 0.10.0: the shared skeleton gains the bearer API listener; this add-on does not use it yet, so its
  behaviour is unchanged

## [0.7.6-0] - 2026-11-05

### Changed

- Use admin-ui lib 0.9.1: info toasts get a blue accent

## [0.7.5-0] - 2026-11-05

### Changed

- Use admin-ui lib 0.9.0: toasts look like the Home Assistant snackbar

## [0.7.4-0] - 2026-11-05

### Changed

- Use admin-ui lib 0.8.1

## [0.7.3-0] - 2026-11-05

### Changed

- Use admin-ui lib 0.8.0 (opt-in topbar options only, the page looks the same)

## [0.7.2-0] - 2026-11-05

### Changed

- Use admin-ui lib 0.7.1: static files and the page carry a strong `ETag` and answer `If-None-Match` with `304`;
  `index.html` is served with `?v=<hash>` asset URLs and stays `no-cache`, so a changed front end is never shown from a
  stale browser cache

## [0.7.1-0] - 2026-11-04

### Changed

- Use admin-ui lib 0.7.0 with HA-style navigation, optional icons and consistent minimum table row heights
- Fix overlapping badge lines and preserve table layout in action cells

## [0.7.0-0] - 2026-11-02

- Change: the web UI is rebuilt on the shared admin-ui library (Preact/htm, lib 0.5.0) and the server runs on its
  skeleton. Same pages and data; the look changes slightly (the library fixes colour contrast), the language follows the
  browser and can be switched, and the tab hash is now `#/keys` (old `#keys` links still work).
- Change: "Apply anyway" now asks to type `remove` (`entfernen` in German) instead of a browser confirm dialog.
- Unchanged contracts: `api/status.json`, `api/health` (200/503), `POST api/sync` (202, 429, `?force=1`) and
  `POST api/preview`. `api/health` and `api/status.json` stay reachable on the optional TCP port without Ingress;
  everything else, including unknown paths, is Ingress only. Error responses additionally carry a `message` field.
- CI: front end and add-on tests run in the lint workflow (job `secrets-sync`).

## [0.6.0-0] - 2026-11-01

- Feature: after a sync that adds or removes key names, the add-on makes the Supervisor re-read `secrets.yaml`, so
  `!secret` references to new keys can be saved in add-on options right away (until now `ha supervisor reload` was
  needed). Value-only changes do not trigger it. It needs no extra permission, is repeated once after 65 s because the
  Supervisor throttles reloads, and a failure is only a warning event (`supervisor_reload_failed`).
- Change: the top bar uses the served add-on icon only; the inline SVG fallback is gone (the icon stays hidden until it
  has loaded).

## [0.5.1-0] - 2026-11-01

- Feature: key names in the web UI are one unit (a click selects the whole name) and a double-click copies the name to
  the clipboard, with a visual flash and a short notice. Falls back to a hidden textarea when the browser blocks the
  Clipboard API inside the ingress frame. This includes the name of a synthetic key.
- Feature: the top bar shows the add-on icon (served by the add-on at `./icon`, a copy of `icon.png`); the inline
  key-chain SVG stays as fallback when the icon cannot be loaded.

## [0.5.0-0] - 2026-10-31

- Feature: redesigned web UI. A sticky 56 px top bar with icon, title, badges (status, items, last sync, version) and
  the buttons Sync now, Preview and Refresh; below it general information, providers and the tabs Keys (with search),
  Synthetic keys, Key usage (with search) and Events. The page is a static shell rendered by JavaScript from
  `api/status.json`; it refreshes every 15 s (paused while the tab is hidden) or on demand. Everything is rendered as
  text, never as markup.
- Feature: when the shrink guard blocks a write, the overview page lists the key names that would be removed, added or
  changed and offers an "Apply anyway" button (forced sync, asks for confirmation). New `guard` block in `state.json`;
  names only, never values.

## [0.4.3-0] - 2026-10-31

- Feature: the overview page has a "Synthetic keys" card with every configured key, its template, the key names it uses
  and its status (`ok`, parsed but not rendered yet, or the error code such as `synthetic_syntax`,
  `synthetic_forbidden`, `synthetic_undefined`). New `synthetic` block in `state.json`.

## [0.4.2-0] - 2026-10-30

- Fix: after a master password change `bw unlock` failed forever with `bw_unlock_failed` because the locally cached key
  no longer matched the new password. The provider now logs in again once and retries the unlock; the error then says to
  check `master_password`.

## [0.4.1-0] - 2026-10-30

- Feature: Bitwarden SSH-key items (type 5) are exported as `<name>_public_key`. The private key (`<name>_private_key`)
  is exported only if the item has a custom field `secrets_sync_export_private_key` with value `true`. The
  `item_skipped` notice now counts only cards and identities.

## [0.4.0-0] - 2026-10-27

- Feature: synthetic keys. New option `synthetic_keys` (list of `name` + `template`) composes keys from other keys with
  a sandboxed Jinja template, e.g. a database URL from user and password (`urlquote`, `substr`, `default`, ...).
  Rendered values are never logged. The image now contains `py3-jinja2`.

## [0.3.1-0] - 2026-10-27

- Fix: archived and trashed Bitwarden items are no longer imported (`archivedDate`/`deletedDate`); only active items
  become secrets. Info event `item_inactive` reports the count.

## [0.3.0-0] - 2026-10-27

- Feature: SOPS git source. New `sops.source: git` with `git_url`, `git_branch`, `git_path`, `git_username`,
  `git_token`; SSH deploy key (`/addon_config/deploy_key`, read-only) or https token, selected by the URL. The image now
  contains `git` and `openssh-client`.
- Feature: change check. New option `check_interval` (default 60 s, 0 = off): a cheap `git ls-remote` starts a sync as
  soon as the repository changed; the regular `interval` stays as fallback. Result shown in the web page and in `check`
  of `state.json`.

## [0.2.0-0] - 2026-10-27

- Feature: secret usage. The add-on scans YAML files for `!secret <key>` and shows keys that are referenced but missing,
  unused keys and the use count with `file:line` locations in the web page (`usage` in `state.json`). New option
  `usage_scan` (`off`, `config`, `all`, default `all`); `all` maps the configs of other add-ons read-only
  (`all_addon_configs:ro`). Event `secret_missing` for referenced keys that are not in `secrets.yaml`.

## [0.1.2-0] - 2026-10-27

- Debug: with `log_level: debug` the Bitwarden provider logs organizations (id, name), collections (id, name,
  organization) and every vault item (name, type, organization, collection ids, whether it was selected). No values and
  no other item fields are logged.
- Info log per sync: number of items listed and whether the organization/collection filter is set.
- `organization_id` / `collection_id` accept the display name or the UUID (names are resolved through `bw list`).
  Unknown or ambiguous names fail with a clear error.
- Warning `bw_filter_empty` when a filter matches no items. Provider notices are now also reported when the cycle fails
  (for example by the shrink guard).

## [0.1.1-0] - 2026-10-27

- Diagnostics: a failed provider now reports its reason in the events (for a rejected Bitwarden login: which server was
  used and which options to check). No secret values are included.

## [0.1.0-1] - 2026-10-27

- Fix: options could not be saved ("Missing option 'bitwarden?'"). The `bitwarden` and `sops` blocks are now always
  present with defaults; HA does not support optional dict keys.

## [0.1.0-0] - 2026-10-27

- Initial release: sync secrets from Bitwarden (`bw` CLI, API key login) and SOPS (age) into `/config/secrets.yaml` and
  optional files below `/config/secrets_files`.
- Ingress status page with per-provider status, key names (added/removed/changed), events, "Sync now" and "Preview".
- `/api/health` and `/api/status.json` for Gatus, optional on port 8099/tcp.
- Safety nets: atomic verified writes, shrink guard, collision detection, last good file is kept on any error.
