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

## Appearance options

Four options are optional. Leave them unset, or empty, to keep the defaults; an update keeps the stored options valid.

| Option         | Meaning                                                                                                   |
| -------------- | --------------------------------------------------------------------------------------------------------- |
| `topbar_icon`  | File name of a square image (shown at 24 px) before the title in the topbar.                              |
| `topbar_logo`  | File name of an image (at most 32 px high) that replaces the title text in the topbar.                    |
| `sidebar_mode` | Visibility mode of the sidebar: `always-on`, `display`, `hidden` or `off`. Default `always-on`.           |
| `toc_mode`     | Visibility mode of the table of contents: `always-on`, `display`, `hidden` or `off`. Default `always-on`. |

The two image options are file names, not paths. Put the files directly into `/share/markdown-renderer/`, the same
directory as `custom.css`. The rules are:

- The file must be a png, jpg, gif, webp or svg image of at most 256 KiB, and the name may only contain letters, digits,
  dots, underscores and hyphens (at most 64 characters, starting with a letter or digit).
- The logo wins over the icon when both are set.
- The files are read once when the app starts. A missing, oversized or malformed file, or an SVG with a script element,
  stops the start with a one-line error in the log. Restart the app after changing a file.

The four modes mean:

- `always-on`: the column is always shown and cannot be hidden.
- `display`: shown by default; readers can hide it.
- `hidden`: hidden by default; readers can show it.
- `off`: the column is absent. With `off` the sidebar keeps only the entries `Projects` and `Status`, so that no link
  becomes unreachable on a narrow screen.

**Per project.** A project can set its own values in the root `.docs.yaml` of its source tree: `icon` and `logo` (image
paths relative to the project tree), `sidebar` and `toc` (one of the four modes). The pair of `icon` and `logo` of a
project replaces the pair of the options for that project as a unit; pages outside a project (the project list and the
status view) use the options. A bad value or a path that is not an image of the allowed types fails the ingest of that
project with a `docs-config` error. A reference to a file that does not exist is only a warning and that key is ignored.

**Per page.** A page can set the visibility mode of its own table of contents with the front matter key `toc`, one of
the four modes. For the table of contents the page wins over `.docs.yaml`, and `.docs.yaml` wins over the option
`toc_mode`. For the sidebar `.docs.yaml` wins over the option `sidebar_mode`. Options per project in the app
configuration do not exist.

**Reader choice.** For the modes `display` and `hidden` the choice of a reader is stored per browser (not per project)
and applies on wide screens only. Below 860 px the sidebar is the menu drawer, and below 1100 px the table of contents
is the collapsible block above the page; in every mode except `off` these keep working as before and the toggles are not
shown. Without JavaScript nothing is hidden, except what `off` removes.

**After an update.** The first start after this update ingests directory projects again once, so that sources that did
not change are republished with the current rules (for example, navigation files such as `_sidebar.md` are no longer
listed as pages). Upload projects have no startup ingest and keep their current content until the next publish.

## Theme adoption

Inside the Home Assistant sidebar the docs follow the active Home Assistant theme, including a change of the theme while
a page is open; no reload is needed. This works when the theme's colour values can be read and the resulting palette
meets the renderer's contrast requirements. Colours are adopted for the page and card background, the text and muted
text, borders, links, the accent, the selection and hover shades, and the code background (derived from the text colour
when the theme does not set one). The corner radius and the alert, highlight, and scrim colours are not adopted; they
stay the renderer's own.

The topbar, and only the topbar, uses the font families of the Home Assistant theme when the device has them installed;
otherwise it uses the renderer's own font. This depends on the family being installed on the device: a web font that
only Home Assistant itself loaded is not available inside the docs frame. The text of the pages keeps the renderer font.

If the values are missing, cannot be read, or the resulting palette fails the contrast checks, the docs use their
default theme instead, which follows the system colour scheme. A page opened directly in a browser tab, outside Home
Assistant, has no Home Assistant theme to read and keeps the theme button in the page header, which cycles the states
system, light and dark and remembers the choice in the browser.

Inside the Home Assistant frame there is no theme button: the theme always follows Home Assistant. A light or dark
choice remembered by the browser is ignored there (it is not deleted, and applies again when the page is opened
directly).

To force a colour regardless of the Home Assistant theme, add a rule with the important flag on a colour token to
`custom.css`; it wins over the adopted value. It is kept only while the resulting colours still pass the contrast
checks, otherwise the docs fall back to their default theme.

The Home Assistant Companion apps have not been verified yet.

## Custom appearance and behavior

Create `/share/markdown-renderer/custom.css` and, optionally, `/share/markdown-renderer/custom.js` to supplement the
built-in stylesheet and scripts. Edit these files in Home Assistant and reload the page to see changes; no app restart
or image build is needed. Either file may be absent. Custom JavaScript runs with the renderer page's browser privileges,
so only trusted administrators should edit it. These files apply to every project and are separate from project data.
