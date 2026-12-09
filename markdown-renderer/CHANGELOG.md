# Changelog

## 2.0.4.0

- Re-ingest unchanged directory sources once after an upgrade of the renderer; upload projects update at the next
  publish.
- Add the options `topbar_icon` and `topbar_logo` and the `.docs.yaml` keys `icon` and `logo` for a topbar image.
- Adopt the topbar typography of the Home Assistant theme when the device has the font family.
- Remove the theme switch inside the Home Assistant frame; the frame always follows the Home Assistant theme.
- Add the option `sidebar_mode` and the `.docs.yaml` key `sidebar` (`always-on`, `display`, `hidden`, `off`).
- Add the option `toc_mode`, the `.docs.yaml` key `toc` and the front matter key `toc` for the table of contents.

## 2.0.3.0

- Read `_sidebar.md`, `_navbar.md` and `_404.md` from a project, with a fixed top bar and a refreshed sidebar look.
- Open images and rendered diagrams in a click-to-zoom lightbox.

## 2.0.2.0

- Adopt the active Home Assistant theme in the sidebar, with live switching and fallbacks to the default theme.

## 2.0.1.0

- Load optional custom CSS and JavaScript from the Home Assistant share directory.

## 2.0.0.0

- Replace the previous Docsify app with the Go Markdown Renderer.
- Serve directory projects through Ingress and accept authenticated CI uploads when enabled.
- Configure projects and token hashes through Home Assistant app options.

The previous app's options and test data are not migrated. Configure new options before starting this version.
