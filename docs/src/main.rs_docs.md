# Documentation: src/main.rs
**File Path:** `src/main.rs`
**File Size:** 2584 bytes (98 lines)
**Generated:** 2025-11-15T12:54:52.907453

---

## Table of Contents
1. [Original Source](#original-source)
2. [High-Level Overview](#high-level-overview)
3. [Detailed Walkthrough](#detailed-walkthrough)
4. [Usage Examples](#usage-examples)
5. [Performance & Security](#performance--security)
6. [Related Files](#related-files)
7. [Testing](#testing)

---

## Original Source

```rust
mod alis;
mod api;
mod asciicast;
mod cli;
mod cmd;
mod config;
mod encoder;
mod fd;
mod file_writer;
mod forwarder;
mod hash;
mod html;
mod leb128;
mod locale;
mod notifier;
mod player;
mod pty;
mod server;
mod session;
mod status;
mod stream;
mod tty;
mod util;

use std::process::{ExitCode, Termination};

use clap::Parser;

use self::cli::{Cli, Commands, Session};

fn main() -> ExitCode {
    let cli = Cli::parse();

    if cli.quiet {
        status::disable();
    }

    let _ = rustls::crypto::ring::default_provider().install_default();

    crate::config::check_legacy_config_file();

    match cli.command {
        Commands::Record(cmd) => {
            let cmd = Session {
                output_file: Some(cmd.file),
                capture_input: cmd.capture_input,
                append: cmd.append,
                output_format: cmd.output_format,
                overwrite: cmd.overwrite,
                command: cmd.command,
                capture_env: cmd.capture_env,
                title: cmd.title,
                idle_time_limit: cmd.idle_time_limit,
                headless: cmd.headless,
                window_size: cmd.window_size,
                stream_local: None,
                stream_remote: None,
                return_: cmd.return_,
                log_file: cmd.log_file,
                server_url: None,
                env: vec!["ASCIINEMA_REC=1".to_owned()],
            };

            cmd.run().report()
        }

        Commands::Stream(cmd) => {
            let cmd = Session {
                output_file: None,
                capture_input: cmd.capture_input,
                append: false,
                output_format: None,
                overwrite: false,
                command: cmd.command,
                capture_env: cmd.capture_env,
                title: cmd.title,
                idle_time_limit: None,
                headless: cmd.headless,
                window_size: cmd.window_size,
                stream_local: cmd.local,
                stream_remote: cmd.remote,
                return_: cmd.return_,
                log_file: cmd.log_file,
                server_url: cmd.server_url,
                env: Vec::new(),
            };

            cmd.run().report()
        }

        Commands::Session(cmd) => cmd.run().report(),
        Commands::Play(cmd) => cmd.run().report(),
        Commands::Cat(cmd) => cmd.run().report(),
        Commands::Convert(cmd) => cmd.run().report(),
        Commands::Upload(cmd) => cmd.run().report(),
        Commands::Auth(cmd) => cmd.run().report(),
    }
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use std::process::{ExitCode, Termination};`
- `use clap::Parser;`
- `use self::cli::{Cli, Commands, Session};`

## Detailed Walkthrough

### Functions

#### `main()`

Function defined in src/main.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

