# Documentation: src/tty/default.rs
**File Path:** `src/tty/default.rs`
**File Size:** 2078 bytes (83 lines)
**Generated:** 2025-11-15T12:54:52.955527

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
use std::fs::File;
use std::io::{Read, Write};
use std::os::fd::{AsFd, AsRawFd};
use std::os::unix::fs::OpenOptionsExt;

use async_trait::async_trait;
use nix::libc;
use nix::pty::Winsize;
use nix::sys::termios::{self, SetArg, Termios};
use tokio::io::unix::AsyncFd;
use tokio::io::{self, Interest};

use super::{Tty, TtySize, TtyTheme};

pub struct DevTty {
    file: AsyncFd<File>,
    settings: libc::termios,
}

impl DevTty {
    pub async fn open() -> anyhow::Result<Self> {
        let file = File::options()
            .read(true)
            .write(true)
            .custom_flags(libc::O_NONBLOCK)
            .open("/dev/tty")?;

        let file = AsyncFd::new(file)?;
        let settings = super::make_raw(&file)?;

        Ok(Self { file, settings })
    }

    pub async fn resize(&mut self, size: TtySize) -> io::Result<()> {
        let xtwinops_seq = format!("\x1b[8;{};{}t", size.1, size.0);
        self.write_all(xtwinops_seq.as_bytes()).await?;

        Ok(())
    }
}

impl Drop for DevTty {
    fn drop(&mut self) {
        let termios = Termios::from(self.settings);
        let _ = termios::tcsetattr(self.file.as_fd(), SetArg::TCSANOW, &termios);
    }
}

#[async_trait(?Send)]
impl Tty for DevTty {
    fn get_size(&self) -> Winsize {
        let mut winsize = Winsize {
            ws_row: 24,
            ws_col: 80,
            ws_xpixel: 0,
            ws_ypixel: 0,
        };

        unsafe { libc::ioctl(self.file.as_raw_fd(), libc::TIOCGWINSZ, &mut winsize) };

        winsize
    }

    async fn get_theme(&mut self) -> Option<TtyTheme> {
        super::get_theme(self).await
    }

    async fn get_version(&mut self) -> Option<String> {
        super::get_version(self).await
    }

    async fn read(&self, buf: &mut [u8]) -> io::Result<usize> {
        self.file
            .async_io(Interest::READABLE, |mut file| file.read(buf))
            .await
    }

    async fn write(&self, buf: &[u8]) -> io::Result<usize> {
        self.file
            .async_io(Interest::WRITABLE, |mut file| file.write(buf))
            .await
    }
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use std::fs::File;`
- `use std::io::{Read, Write};`
- `use std::os::fd::{AsFd, AsRawFd};`
- `use std::os::unix::fs::OpenOptionsExt;`
- `use async_trait::async_trait;`
- `use nix::libc;`
- `use nix::pty::Winsize;`
- `use nix::sys::termios::{self, SetArg, Termios};`
- `use tokio::io::unix::AsyncFd;`
- `use tokio::io::{self, Interest};`

## Detailed Walkthrough

### Functions

#### `open()`

Function defined in src/tty/default.rs

#### `resize()`

Function defined in src/tty/default.rs

#### `drop()`

Function defined in src/tty/default.rs

#### `get_size()`

Function defined in src/tty/default.rs

#### `get_theme()`

Function defined in src/tty/default.rs

#### `get_version()`

Function defined in src/tty/default.rs

#### `read()`

Function defined in src/tty/default.rs

#### `write()`

Function defined in src/tty/default.rs

### Structs

#### `DevTty`

Struct defined in src/tty/default.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

- ⚠️ Contains `unsafe` code blocks - requires careful review

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

