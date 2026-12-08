# Markdown Renderer

[![Version][release-shield]][release]

Home Assistant app for reading Markdown documentation through Ingress. It supports read-only directory projects and
uploads from CI. See [DOCS.md](DOCS.md) for configuration and publishing.

The add-on build takes its binary from the versioned renderer image named in the Dockerfile; that image must be
available before the add-on build runs. Real Home Assistant verification and Git/webhook support are still pending.

[release-shield]: https://img.shields.io/badge/version-v2.0.2-blue.svg
[release]: https://github.com/akentner/homeassistant-addons/tree/main/markdown-renderer
