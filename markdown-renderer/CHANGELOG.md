# Changelog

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
