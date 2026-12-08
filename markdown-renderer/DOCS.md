# Markdown Renderer

The app serves Markdown projects in the Home Assistant sidebar using Ingress. Configure at least one project before
starting it. Directory projects can use `/share`, `/media`, or `/config/docs`; those locations are mounted read-only.
`/config` in this container is the Home Assistant configuration directory (often called `/homeassistant` on the host).

For example, after putting Markdown files under the Home Assistant share directory `docs`:

```yaml
projects:
  - name: docs
    type: dir
    path: /share/docs
tokens: []
publish_enabled: false
```

The app replaces the old Markdown Renderer app. Its old `directories`, `kroki_url`, and `debug` settings are not
supported. Remove the old options and enter the new options before starting the replacement; old settings and test data
are not migrated.

## Publishing from CI

Run `mdr token --name github-ci` with an `mdr` binary. Keep its first line in the CI secret store. Take the name and
hash from its second line and add the project name to the HA options, for example:

```yaml
projects:
  - name: handbook
    type: upload
tokens:
  - project: handbook
    name: github-ci
    sha256: 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef
publish_enabled: true
```

The hash above is only an example. In the app's HA network settings, also enable the `8100/tcp` port mapping. Both the
option and the network mapping are required for an external publisher. The sidebar Ingress port is not exposed as a host
port. See the renderer's `docs/publishing.md` for the publish API and CI workflow.

This app currently supports directory and upload projects. Git sources and webhooks follow Phase 6.

## Custom appearance and behavior

Create `/share/markdown-renderer/custom.css` and, optionally, `/share/markdown-renderer/custom.js` to supplement the
built-in stylesheet and scripts. Edit these files in Home Assistant and reload the page to see changes; no app restart
or image build is needed. Either file may be absent. Custom JavaScript runs with the renderer page's browser privileges,
so only trusted administrators should edit it. These files apply to every project and are separate from project data.
