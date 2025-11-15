# Books and Documents Index

## By Title (A–Z)

### A
- [alis.rs](../src/alis.rs) - Alis module
- [api.rs](../src/api.rs) - API module for server communication
- [asciicast.rs](../src/asciicast.rs) - Asciicast format handler (v1, v2, v3)
- [asciinema changelog](../CHANGELOG.md) - Complete version history from v3.0.1 to v0.1
- [asciinema-player.css](../assets/asciinema-player.css) - Player stylesheet
- [asciinema-player.min.js](../assets/asciinema-player.min.js) - Player JavaScript (minified)
- [auth.rs](../src/cmd/auth.rs) - Authentication command implementation

### B
- [bug-report.yml](../.github/ISSUE_TEMPLATE/bug-report.yml) - GitHub bug report template
- [build.rs](../build.rs) - Build script for generating man pages and shell completions

### C
- [cat.rs](../src/cmd/cat.rs) - Cat command implementation
- [ci.yml](../.github/workflows/ci.yml) - Continuous Integration workflow
- [cli.rs](../src/cli.rs) - Command-line interface definitions
- [config.toml](../.cargo/config.toml) - Cargo configuration
- [config.yml](../.github/ISSUE_TEMPLATE/config.yml) - GitHub issue template configuration
- [config.rs](../src/config.rs) - Configuration management
- [Contributing to asciinema](../CONTRIBUTING.md) - Contribution guidelines
- [convert.rs](../src/cmd/convert.rs) - Convert command implementation

### D
- [default.nix](../default.nix) - Nix package definition
- [default.rs](../src/tty/default.rs) - Default TTY implementation
- [demo.cast](../tests/casts/demo.cast) - Demo recording file
- [demo.json](../tests/casts/demo.json) - Demo recording (JSON format)
- [dependabot.yml](../.github/dependabot.yml) - Dependabot configuration
- [Dockerfile](../Dockerfile) - Docker container definition

### E
- [encoder/asciicast.rs](../src/encoder/asciicast.rs) - Asciicast encoder
- [encoder/mod.rs](../src/encoder/mod.rs) - Encoder module definitions
- [encoder/raw.rs](../src/encoder/raw.rs) - Raw output encoder
- [encoder/txt.rs](../src/encoder/txt.rs) - Plain text encoder

### F
- [fd.rs](../src/fd.rs) - File descriptor utilities
- [file_writer.rs](../src/file_writer.rs) - File writing utilities
- [flake.lock](../flake.lock) - Nix flake lock file
- [flake.nix](../flake.nix) - Nix flake configuration
- [forwarder.rs](../src/forwarder.rs) - Output forwarding module
- [full-v1.json](../tests/casts/full-v1.json) - Full v1 format test recording
- [full-v2.cast](../tests/casts/full-v2.cast) - Full v2 format test recording
- [full-v3.cast](../tests/casts/full-v3.cast) - Full v3 format test recording

### H
- [hash.rs](../src/hash.rs) - Hashing utilities
- [html.rs](../src/html.rs) - HTML generation

### I
- [index.html](../assets/index.html) - Player HTML page
- [integration.sh](../tests/integration.sh) - Integration test script

### L
- [leb128.rs](../src/leb128.rs) - LEB128 encoding/decoding
- [LICENSE](../LICENSE) - GPL-3.0-or-later license

### M
- [macos.rs](../src/tty/macos.rs) - macOS-specific TTY implementation
- [main.rs](../src/main.rs) - Main entry point
- [minimal-v1.json](../tests/casts/minimal-v1.json) - Minimal v1 format test recording
- [minimal-v2.cast](../tests/casts/minimal-v2.cast) - Minimal v2 format test recording
- [minimal-v3.cast](../tests/casts/minimal-v3.cast) - Minimal v3 format test recording
- [mod.rs](../src/cmd/mod.rs) - Command module definitions

### N
- [notifier.rs](../src/notifier.rs) - Desktop notification module
- [nulls-v1.json](../tests/casts/nulls-v1.json) - Null values test (v1)
- [nulls-v2.cast](../tests/casts/nulls-v2.cast) - Null values test (v2)

### P
- [play.rs](../src/cmd/play.rs) - Play command implementation
- [player.rs](../src/player.rs) - Playback engine
- [pty.rs](../src/pty.rs) - Pseudo-terminal utilities

### R
- [README.md](../README.md) - Terminal session recorder, streamer, and player
- [release.yml](../.github/workflows/release.yml) - Release workflow

### S
- [server.rs](../src/server.rs) - HTTP server for local streaming
- [session.rs](../src/cmd/session.rs) - Session command implementation
- [session.rs](../src/session.rs) - Session management
- [shell.nix](../shell.nix) - Nix shell environment
- [status.rs](../src/status.rs) - Status message utilities
- [stream.rs](../src/stream.rs) - Streaming functionality

### T
- [tty.rs](../src/tty.rs) - TTY module

### U
- [upload.rs](../src/cmd/upload.rs) - Upload command implementation
- [util.rs](../src/asciicast/util.rs) - Asciicast utilities
- [util.rs](../src/util.rs) - General utilities

### V
- [v1.rs](../src/asciicast/v1.rs) - Asciicast v1 format parser
- [v2.rs](../src/asciicast/v2.rs) - Asciicast v2 format parser
- [v3.rs](../src/asciicast/v3.rs) - Asciicast v3 format parser

---

## By Folder

### Root Directory
- [.gitattributes](../.gitattributes)
- [.gitignore](../.gitignore)
- [build.rs](../build.rs) - Build script for generating man pages and shell completions
- [Cargo.lock](../Cargo.lock)
- [Cargo.toml](../Cargo.toml) - Package: asciinema v3.0.1 by Marcin Kulik
- [CHANGELOG.md](../CHANGELOG.md) - Complete version history from v3.0.1 to v0.1
- [CONTRIBUTING.md](../CONTRIBUTING.md) - Contribution guidelines
- [default.nix](../default.nix) - Nix package definition
- [Dockerfile](../Dockerfile) - Docker container definition
- [flake.lock](../flake.lock) - Nix flake lock file
- [flake.nix](../flake.nix) - Nix flake configuration
- [LICENSE](../LICENSE) - GPL-3.0-or-later license
- [README.md](../README.md) - Terminal session recorder, streamer, and player
- [shell.nix](../shell.nix) - Nix shell environment

### .cargo/
- [config.toml](../.cargo/config.toml) - Cargo configuration

### .github/
- [dependabot.yml](../.github/dependabot.yml) - Dependabot configuration

#### .github/ISSUE_TEMPLATE/
- [bug-report.yml](../.github/ISSUE_TEMPLATE/bug-report.yml) - GitHub bug report template
- [config.yml](../.github/ISSUE_TEMPLATE/config.yml) - GitHub issue template configuration

#### .github/workflows/
- [ci.yml](../.github/workflows/ci.yml) - Continuous Integration workflow
- [release.yml](../.github/workflows/release.yml) - Release workflow

### assets/
- [asciinema-player.css](../assets/asciinema-player.css) - Player stylesheet
- [asciinema-player.min.js](../assets/asciinema-player.min.js) - Player JavaScript (minified)
- [index.html](../assets/index.html) - Player HTML page

### src/
- [alis.rs](../src/alis.rs) - Alis module
- [api.rs](../src/api.rs) - API module for server communication
- [asciicast.rs](../src/asciicast.rs) - Asciicast format handler (v1, v2, v3)
- [cli.rs](../src/cli.rs) - Command-line interface definitions
- [config.rs](../src/config.rs) - Configuration management
- [fd.rs](../src/fd.rs) - File descriptor utilities
- [file_writer.rs](../src/file_writer.rs) - File writing utilities
- [forwarder.rs](../src/forwarder.rs) - Output forwarding module
- [hash.rs](../src/hash.rs) - Hashing utilities
- [html.rs](../src/html.rs) - HTML generation
- [leb128.rs](../src/leb128.rs) - LEB128 encoding/decoding
- [locale.rs](../src/locale.rs) - Locale detection
- [main.rs](../src/main.rs) - Main entry point
- [notifier.rs](../src/notifier.rs) - Desktop notification module
- [player.rs](../src/player.rs) - Playback engine
- [pty.rs](../src/pty.rs) - Pseudo-terminal utilities
- [server.rs](../src/server.rs) - HTTP server for local streaming
- [session.rs](../src/session.rs) - Session management
- [status.rs](../src/status.rs) - Status message utilities
- [stream.rs](../src/stream.rs) - Streaming functionality
- [tty.rs](../src/tty.rs) - TTY module
- [util.rs](../src/util.rs) - General utilities

#### src/asciicast/
- [util.rs](../src/asciicast/util.rs) - Asciicast utilities
- [v1.rs](../src/asciicast/v1.rs) - Asciicast v1 format parser
- [v2.rs](../src/asciicast/v2.rs) - Asciicast v2 format parser
- [v3.rs](../src/asciicast/v3.rs) - Asciicast v3 format parser

#### src/cmd/
- [auth.rs](../src/cmd/auth.rs) - Authentication command implementation
- [cat.rs](../src/cmd/cat.rs) - Cat command implementation
- [convert.rs](../src/cmd/convert.rs) - Convert command implementation
- [mod.rs](../src/cmd/mod.rs) - Command module definitions
- [play.rs](../src/cmd/play.rs) - Play command implementation
- [session.rs](../src/cmd/session.rs) - Session command implementation
- [upload.rs](../src/cmd/upload.rs) - Upload command implementation

#### src/encoder/
- [asciicast.rs](../src/encoder/asciicast.rs) - Asciicast encoder
- [mod.rs](../src/encoder/mod.rs) - Encoder module definitions
- [raw.rs](../src/encoder/raw.rs) - Raw output encoder
- [txt.rs](../src/encoder/txt.rs) - Plain text encoder

#### src/tty/
- [default.rs](../src/tty/default.rs) - Default TTY implementation
- [macos.rs](../src/tty/macos.rs) - macOS-specific TTY implementation

### tests/
- [integration.sh](../tests/integration.sh) - Integration test script

#### tests/casts/
- [demo.cast](../tests/casts/demo.cast) - Demo recording file
- [demo.json](../tests/casts/demo.json) - Demo recording (JSON format)
- [full-v1.json](../tests/casts/full-v1.json) - Full v1 format test recording
- [full-v2.cast](../tests/casts/full-v2.cast) - Full v2 format test recording
- [full-v3.cast](../tests/casts/full-v3.cast) - Full v3 format test recording
- [minimal-v1.json](../tests/casts/minimal-v1.json) - Minimal v1 format test recording
- [minimal-v2.cast](../tests/casts/minimal-v2.cast) - Minimal v2 format test recording
- [minimal-v3.cast](../tests/casts/minimal-v3.cast) - Minimal v3 format test recording
- [nulls-v1.json](../tests/casts/nulls-v1.json) - Null values test (v1)
- [nulls-v2.cast](../tests/casts/nulls-v2.cast) - Null values test (v2)

---

**Total Documents:** 71 files indexed

**Project:** asciinema v3.0.1
**Author:** Marcin Kulik <m@ku1ik.com>
**License:** GPL-3.0-or-later
**Repository:** https://github.com/asciinema/asciinema
**Description:** Terminal session recorder, streamer, and player
