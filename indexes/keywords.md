# Keywords Index

## A

### API
- [src/api.rs](../src/api.rs) - API module for server communication
- [README.md](../README.md) - Server integration information

### asciicast
- [src/asciicast.rs](../src/asciicast.rs) - Main asciicast module
- [src/asciicast/v1.rs](../src/asciicast/v1.rs) - Version 1 parser
- [src/asciicast/v2.rs](../src/asciicast/v2.rs) - Version 2 parser
- [src/asciicast/v3.rs](../src/asciicast/v3.rs) - Version 3 parser
- [src/asciicast/util.rs](../src/asciicast/util.rs) - Utilities
- [src/encoder/asciicast.rs](../src/encoder/asciicast.rs) - Encoder
- [tests/casts/](../tests/casts/) - Test recordings

### async
- [Cargo.toml](../Cargo.toml) - tokio, async-trait dependencies
- [src/server.rs](../src/server.rs) - Async HTTP server

### authentication
- [src/cmd/auth.rs](../src/cmd/auth.rs) - Auth command
- [src/cli.rs](../src/cli.rs) - Auth CLI interface
- [README.md](../README.md) - Authentication information

### axum
- [Cargo.toml](../Cargo.toml) - HTTP framework dependency
- [src/server.rs](../src/server.rs) - Web server implementation

## B

### build
- [build.rs](../build.rs) - Build script
- [Cargo.toml](../Cargo.toml) - Build configuration
- [.github/workflows/ci.yml](../.github/workflows/ci.yml) - CI build process

## C

### cargo
- [Cargo.toml](../Cargo.toml) - Package manifest
- [Cargo.lock](../Cargo.lock) - Dependency lock file
- [.cargo/config.toml](../.cargo/config.toml) - Cargo configuration

### changelog
- [CHANGELOG.md](../CHANGELOG.md) - Complete version history

### CI/CD
- [.github/workflows/ci.yml](../.github/workflows/ci.yml) - Continuous Integration
- [.github/workflows/release.yml](../.github/workflows/release.yml) - Release workflow
- [.github/dependabot.yml](../.github/dependabot.yml) - Dependency updates

### clap
- [Cargo.toml](../Cargo.toml) - CLI parsing library
- [src/cli.rs](../src/cli.rs) - CLI definitions
- [build.rs](../build.rs) - Man page and completion generation

### CLI
- [src/cli.rs](../src/cli.rs) - Command-line interface
- [src/main.rs](../src/main.rs) - Entry point
- [README.md](../README.md) - CLI documentation

### command-line
- [src/cmd/](../src/cmd/) - All command implementations
- [src/cmd/auth.rs](../src/cmd/auth.rs) - Auth command
- [src/cmd/cat.rs](../src/cmd/cat.rs) - Cat command
- [src/cmd/convert.rs](../src/cmd/convert.rs) - Convert command
- [src/cmd/play.rs](../src/cmd/play.rs) - Play command
- [src/cmd/session.rs](../src/cmd/session.rs) - Session command
- [src/cmd/upload.rs](../src/cmd/upload.rs) - Upload command

### concatenation
- [src/cmd/cat.rs](../src/cmd/cat.rs) - Concatenate recordings

### configuration
- [src/config.rs](../src/config.rs) - Configuration management
- [.cargo/config.toml](../.cargo/config.toml) - Cargo config

### contributing
- [CONTRIBUTING.md](../CONTRIBUTING.md) - Contribution guidelines

### conversion
- [src/cmd/convert.rs](../src/cmd/convert.rs) - Format conversion
- [src/encoder/](../src/encoder/) - Output encoders

## D

### dependabot
- [.github/dependabot.yml](../.github/dependabot.yml) - Dependency automation

### docker
- [Dockerfile](../Dockerfile) - Container definition

### documentation
- [README.md](../README.md) - Main documentation
- [CHANGELOG.md](../CHANGELOG.md) - Change history
- [CONTRIBUTING.md](../CONTRIBUTING.md) - Contributing guide

## E

### encoder
- [src/encoder/mod.rs](../src/encoder/mod.rs) - Encoder module
- [src/encoder/asciicast.rs](../src/encoder/asciicast.rs) - Asciicast encoder
- [src/encoder/raw.rs](../src/encoder/raw.rs) - Raw encoder
- [src/encoder/txt.rs](../src/encoder/txt.rs) - Text encoder

### events
- [src/asciicast.rs](../src/asciicast.rs) - Event definitions (Output, Input, Resize, Marker, Exit)
- [src/asciicast/v3.rs](../src/asciicast/v3.rs) - V3 event handling

## F

### file-descriptor
- [src/fd.rs](../src/fd.rs) - File descriptor utilities

### file-formats
- [src/asciicast/v1.rs](../src/asciicast/v1.rs) - V1 format
- [src/asciicast/v2.rs](../src/asciicast/v2.rs) - V2 format
- [src/asciicast/v3.rs](../src/asciicast/v3.rs) - V3 format
- [src/encoder/raw.rs](../src/encoder/raw.rs) - Raw format
- [src/encoder/txt.rs](../src/encoder/txt.rs) - Text format

### forwarder
- [src/forwarder.rs](../src/forwarder.rs) - Output forwarding

## G

### GitHub
- [.github/](../.github/) - GitHub configuration
- [.github/workflows/](../.github/workflows/) - Workflows
- [.github/ISSUE_TEMPLATE/](../.github/ISSUE_TEMPLATE/) - Issue templates

### GPL
- [LICENSE](../LICENSE) - GPL-3.0-or-later license
- [Cargo.toml](../Cargo.toml) - License identifier

## H

### hash
- [src/hash.rs](../src/hash.rs) - Hashing utilities

### headless
- [src/cli.rs](../src/cli.rs) - Headless mode option
- [README.md](../README.md) - Headless mode documentation

### HTML
- [src/html.rs](../src/html.rs) - HTML generation
- [assets/index.html](../assets/index.html) - Player HTML

### HTTP
- [src/server.rs](../src/server.rs) - HTTP server
- [src/api.rs](../src/api.rs) - HTTP client
- [Cargo.toml](../Cargo.toml) - reqwest, axum dependencies

## I

### idle-time-limit
- [src/asciicast.rs](../src/asciicast.rs) - Idle time limiting function
- [src/cli.rs](../src/cli.rs) - CLI option
- [CHANGELOG.md](../CHANGELOG.md) - Feature history

### integration-tests
- [tests/integration.sh](../tests/integration.sh) - Integration test script
- [tests/casts/](../tests/casts/) - Test recordings

### input-capture
- [src/cli.rs](../src/cli.rs) - Input capture option
- [src/session.rs](../src/session.rs) - Session input handling

## J

### JSON
- [src/asciicast/v1.rs](../src/asciicast/v1.rs) - JSON format (v1)
- [src/asciicast/v2.rs](../src/asciicast/v2.rs) - JSON Lines format (v2)
- [tests/casts/*.json](../tests/casts/) - JSON test files
- [Cargo.toml](../Cargo.toml) - serde_json dependency

## L

### LEB128
- [src/leb128.rs](../src/leb128.rs) - LEB128 encoding/decoding

### license
- [LICENSE](../LICENSE) - GPL-3.0-or-later
- [Cargo.toml](../Cargo.toml) - License metadata

### live-streaming
- [src/stream.rs](../src/stream.rs) - Streaming functionality
- [src/server.rs](../src/server.rs) - Local HTTP server
- [src/cmd/session.rs](../src/cmd/session.rs) - Session command
- [README.md](../README.md) - Streaming documentation
- [CHANGELOG.md](../CHANGELOG.md) - Streaming features

### locale
- [src/locale.rs](../src/locale.rs) - Locale detection

## M

### macOS
- [src/tty/macos.rs](../src/tty/macos.rs) - macOS TTY implementation
- [README.md](../README.md) - macOS support
- [Cargo.toml](../Cargo.toml) - macOS feature flag

### marker
- [src/asciicast.rs](../src/asciicast.rs) - Marker events
- [src/cli.rs](../src/cli.rs) - Pause on markers option
- [CHANGELOG.md](../CHANGELOG.md) - Marker feature history

### metadata
- [src/asciicast.rs](../src/asciicast.rs) - Header metadata
- [Cargo.toml](../Cargo.toml) - Package metadata

## N

### networking
- [src/api.rs](../src/api.rs) - Network client
- [src/server.rs](../src/server.rs) - Network server
- [Cargo.toml](../Cargo.toml) - reqwest, axum, tokio

### nix
- [flake.nix](../flake.nix) - Nix flake
- [flake.lock](../flake.lock) - Flake lock
- [default.nix](../default.nix) - Nix package
- [shell.nix](../shell.nix) - Development shell
- [.github/workflows/ci.yml](../.github/workflows/ci.yml) - Nix in CI

### notifier
- [src/notifier.rs](../src/notifier.rs) - Desktop notifications
- [CHANGELOG.md](../CHANGELOG.md) - Notification features

## P

### parser
- [src/asciicast/v1.rs](../src/asciicast/v1.rs) - V1 parser
- [src/asciicast/v2.rs](../src/asciicast/v2.rs) - V2 parser
- [src/asciicast/v3.rs](../src/asciicast/v3.rs) - V3 parser
- [src/asciicast.rs](../src/asciicast.rs) - Parser dispatcher

### playback
- [src/cmd/play.rs](../src/cmd/play.rs) - Play command
- [src/player.rs](../src/player.rs) - Playback engine
- [assets/asciinema-player.min.js](../assets/asciinema-player.min.js) - Web player
- [assets/index.html](../assets/index.html) - Player page

### player
- [src/player.rs](../src/player.rs) - Terminal player
- [assets/asciinema-player.min.js](../assets/asciinema-player.min.js) - Web player
- [assets/asciinema-player.css](../assets/asciinema-player.css) - Player styles

### PTY
- [src/pty.rs](../src/pty.rs) - Pseudo-terminal utilities
- [Cargo.toml](../Cargo.toml) - nix dependency for PTY

## R

### recording
- [src/cmd/session.rs](../src/cmd/session.rs) - Recording with streaming
- [src/session.rs](../src/session.rs) - Session management
- [README.md](../README.md) - Recording documentation
- [CHANGELOG.md](../CHANGELOG.md) - Recording features

### reqwest
- [Cargo.toml](../Cargo.toml) - HTTP client library
- [src/api.rs](../src/api.rs) - API client

### resize
- [src/asciicast.rs](../src/asciicast.rs) - Resize events
- [src/cli.rs](../src/cli.rs) - Auto-resize option
- [CHANGELOG.md](../CHANGELOG.md) - Resize capture

### Rust
- [Cargo.toml](../Cargo.toml) - Rust package
- [src/](../src/) - Rust source code
- [README.md](../README.md) - Rust implementation
- [CHANGELOG.md](../CHANGELOG.md) - Rust rewrite (v3.0.0)

## S

### serde
- [Cargo.toml](../Cargo.toml) - Serialization library
- [src/asciicast/](../src/asciicast/) - JSON serialization

### server
- [src/server.rs](../src/server.rs) - HTTP server
- [src/api.rs](../src/api.rs) - Server communication
- [README.md](../README.md) - Server integration

### session
- [src/cmd/session.rs](../src/cmd/session.rs) - Session command
- [src/session.rs](../src/session.rs) - Session management
- [README.md](../README.md) - Session documentation

### streaming
- [src/stream.rs](../src/stream.rs) - Streaming module
- [src/server.rs](../src/server.rs) - Local streaming
- [README.md](../README.md) - Streaming features
- [CHANGELOG.md](../CHANGELOG.md) - Streaming history

## T

### terminal
- [src/tty.rs](../src/tty.rs) - TTY module
- [src/tty/default.rs](../src/tty/default.rs) - Default TTY
- [src/tty/macos.rs](../src/tty/macos.rs) - macOS TTY
- [src/pty.rs](../src/pty.rs) - PTY utilities
- [README.md](../README.md) - Terminal recording

### testing
- [tests/integration.sh](../tests/integration.sh) - Integration tests
- [tests/casts/](../tests/casts/) - Test recordings
- [src/asciicast.rs](../src/asciicast.rs) - Unit tests
- [.github/workflows/ci.yml](../.github/workflows/ci.yml) - CI testing

### theme
- [src/asciicast.rs](../src/asciicast.rs) - Theme metadata
- [src/tty.rs](../src/tty.rs) - Theme capture
- [CHANGELOG.md](../CHANGELOG.md) - Theme capture feature

### tokio
- [Cargo.toml](../Cargo.toml) - Async runtime
- [src/server.rs](../src/server.rs) - Async server

### TTY
- [src/tty.rs](../src/tty.rs) - TTY module
- [src/tty/default.rs](../src/tty/default.rs) - Default implementation
- [src/tty/macos.rs](../src/tty/macos.rs) - macOS implementation

## U

### upload
- [src/cmd/upload.rs](../src/cmd/upload.rs) - Upload command
- [src/api.rs](../src/api.rs) - Upload API
- [README.md](../README.md) - Upload documentation

### utilities
- [src/util.rs](../src/util.rs) - General utilities
- [src/asciicast/util.rs](../src/asciicast/util.rs) - Asciicast utilities
- [src/fd.rs](../src/fd.rs) - File descriptor utilities
- [src/hash.rs](../src/hash.rs) - Hashing utilities

## V

### version
- [CHANGELOG.md](../CHANGELOG.md) - Version history
- [Cargo.toml](../Cargo.toml) - Current version (3.0.1)
- [src/asciicast/v1.rs](../src/asciicast/v1.rs) - Format v1
- [src/asciicast/v2.rs](../src/asciicast/v2.rs) - Format v2
- [src/asciicast/v3.rs](../src/asciicast/v3.rs) - Format v3

## W

### web-player
- [assets/asciinema-player.min.js](../assets/asciinema-player.min.js) - Player JavaScript
- [assets/asciinema-player.css](../assets/asciinema-player.css) - Player styles
- [assets/index.html](../assets/index.html) - Player HTML

### WebSocket
- [Cargo.toml](../Cargo.toml) - tokio-tungstenite dependency
- [assets/index.html](../assets/index.html) - WebSocket client
- [src/server.rs](../src/server.rs) - WebSocket server

### workflow
- [.github/workflows/ci.yml](../.github/workflows/ci.yml) - CI workflow
- [.github/workflows/release.yml](../.github/workflows/release.yml) - Release workflow

---

**Total Keywords:** 89 categories
**Documents Referenced:** 71 files
**Last Updated:** 2025-11-15

**Note:** This index maps keywords to relevant documents in the asciinema project. Each keyword links to files where that concept is implemented, documented, or tested.
