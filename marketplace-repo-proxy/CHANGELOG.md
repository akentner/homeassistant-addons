# Changelog

All notable changes to the **Marketplace Repo Proxy** add-on are documented in this file. The add-on is our own code
with no upstream project, so every entry is add-on specific.

## [0.1.0.4] - 2026-12-06

### Changed

- The add-on version is now written `X.Y.Z.NN` instead of with a dash counter. This release continues the counter
  (`0.1.0-3` → `0.1.0.4`), so Home Assistant can order versions and its update entity switches on when an update is
  available. No functional change. The management page accepts the new build-version form (`X.Y.Z.N`) in its top bar.

## [0.1.0-3] - 2026-11-30

### Added

- Management page in Home Assistant (ingress, sidebar panel "Repo Proxy" and **Open Web UI**, administrators only) with
  the views Repositories, Access and Info, in German and English
- The full add-on version in the page's top bar, written into the image at build time
- Repositories view: sync state per repository, one global **Sync now** button and a registration column that appears
  only when registration data exists
- Registration column: the registration value of `/data/supervisor.json` with its fixed message and, while a rotation of
  the `local` URL is open (`rotations[]`), a second badge **Rotation open** with its start time and a note. It is a flag
  next to the four registration values, not a fifth value, and it shows no slug, no URL and no Supervisor text
- Access view: add users, show their store URLs on demand, revoke and rotate them with type-to-confirm dialogs,
  read-only system users, source badges, inactive entries and the last fetch per user
- Info view: how to add a store URL, reverse proxy notes and the rotation procedure
- Fetch sink: a forwarder for lighttpd's access log and the `fetchlog` service record the last fetch per user in
  `/data/last-fetch.json` (mode 0600, no hash) and log `fetch: {user} → {owner}/{repo}`
- `internal/verify-marketplace-repo-proxy-gui.sh`: proves the page, the access actions and the fetch sink in the built
  image without GitHub

### Changed

- lighttpd's access log goes only into the fetch sink; no hash and no request line is written anywhere
- The add-on has an ingress panel (port 8099 inside the container, never published)
- The management page reads `/data/supervisor.json` tolerantly: only `repositories[]` and `rotations[]`, every other key
  and every malformed entry is ignored, and the row of a repository that is no longer configured is not shown
- The leftover note covers a store repository whose removal failed, not only an earlier URL
- DOCS.md documents the management page, the `/data/last-fetch.json` contract and the updated security notes

## [0.1.0-2] - 2026-11-19

### Added

- Supervisor integration: the manifest has `hassio_api: true` and `hassio_role: manager`, and a single client is limited
  to four store calls (`GET`/`POST /store/repositories`, `DELETE /store/repositories/{slug}`, `POST /store/reload`),
  checked before any network I/O; the Supervisor token is used only by the sync process
- Self-registration: one system user `local` per repository whose internal store URL is added to the local add-on store
  after the first successful sync. `register_local` now takes effect: after the update the add-on registers its
  configured repositories automatically (set it to `false` before the update to prevent that)
- Store reload after upstream changes of a registered repository, at most once per sync interval; a deferred reload
  survives a restart
- `mrp local status`, `mrp local rotate {owner/repo} --yes` (revokes the old `local` URL at once, after a warning that
  add-ons installed from the old store repository get no updates until they are reinstalled) and
  `mrp local remove {owner/repo}`; a store repository is never removed automatically and never by force
- Leftover reporting (`in_use`, `error`, `interrupted`, `orphaned`) in the log, in `mrp local status` and in
  `/data/supervisor.json`. A failed `mrp local remove` (`error: remove_failed`) is reported as a leftover with the
  reason `error`, so the registration of that repository shows `leftover`
- Open rotations: a rotation whose add gets no answer from the Supervisor answers `error: add_unconfirmed` and stays
  open. Both URLs keep serving until the store list settles it, and it is rolled back no earlier than two sync intervals
  after the latest add. A candidate that was given up is watched for seven more days (`tombstones[]`) and reported as a
  leftover when it appears in the store after all. A second `mrp local rotate` meanwhile answers
  `error: rotation_pending`. Open rotations are listed in `rotations[]` of `/data/supervisor.json`
- `/data/supervisor.json` contract for the management page of a later version, with the registration status values
  `registered`, `missing`, `leftover` and `error`
- `/data/supervisor.json` never holds Supervisor error text: `supervisor.last_error` is a fixed code (`timeout`,
  `unreachable` or `http_error`), and `reload.message` and `leftovers[].message` are fixed English texts. The
  Supervisor's own text goes to the add-on log only, with access hashes masked
- Fake Supervisor container in `internal/verify-marketplace-repo-proxy.sh`, which proves registration, store reload,
  rotation, removal, leftovers and token hygiene in the built image
- Documentation of the store registration, the `supervisor.json` contract and the manager role in [DOCS.md](DOCS.md)

### Changed

- The user labels `local` and `local.*` are reserved for the store registration (`mrp users add|revoke` answer
  `user_reserved`)
- The Supervisor security rating of the add-on drops from 7 to 6 (manager role)

## [0.1.0-1] - 2026-11-18

### Added

- Sync service: fetches every configured private GitHub repository with a read-only token (passed only through the
  environment) at start, every `sync_interval` minutes and on request, and writes `/data/status.json` with the status
  codes `pending`, `ok`, `auth_failed`, `not_found`, `no_repository_yaml` and `fetch_failed`
- Read-only smart-HTTP serving (lighttpd + `git http-backend`) under per-user store URLs
  `http://{hostname}:8080/repo/{owner}/{repo}/{hash}` with random 128-bit access hashes; pushes are refused
- Options `github_token`, `sync_interval`, `public_url`, `repositories`, `register_local` and `api_enabled` (the last
  two without effect yet), with English and German translations
- `mrp` CLI inside the container: `users add|list|url|revoke`, `sync` and `reconcile`
- `access-watch` service: applies every change to `/data/access.json`, including hand edits, within about a second
- Startup log with every configured repository and its users' masked store URLs (internal and, with `public_url`,
  public)
- `internal/verify-marketplace-repo-proxy.sh`: proves cloning, sync, the 404/403 matrix, revocation and secret hygiene
  in the built image against a local upstream fixture
- Documentation of options, store URLs, user management and the `access.json`, `status.json` and sync trigger contracts
  in [DOCS.md](DOCS.md)

### Changed

- The placeholder start script is replaced by s6 services: `run.sh` is now the oneshot `init`, and s6-overlay supervises
  the longruns `sync`, `lighttpd` and `access-watch`

## [0.1.0-0] - 2026-11-16

### Added

- Add-on scaffold (manifest, build, Dockerfile, placeholder `run.sh`); the goal is described in [GOAL.md](GOAL.md)
