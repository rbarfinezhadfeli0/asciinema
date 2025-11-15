# Documentation: src/fd.rs
**File Path:** `src/fd.rs`
**File Size:** 418 bytes (17 lines)
**Generated:** 2025-11-15T12:54:52.952647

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
use std::io;
use std::os::fd::AsFd;

use nix::fcntl::{self, FcntlArg::*, OFlag};

pub trait FdExt: AsFd {
    fn set_nonblocking(&self) -> io::Result<()> {
        let flags = fcntl::fcntl(self.as_fd(), F_GETFL)?;
        let mut oflags = OFlag::from_bits_truncate(flags);
        oflags |= OFlag::O_NONBLOCK;
        fcntl::fcntl(self.as_fd(), F_SETFL(oflags))?;

        Ok(())
    }
}

impl<T: AsFd> FdExt for T {}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use std::io;`
- `use std::os::fd::AsFd;`
- `use nix::fcntl::{self, FcntlArg::*, OFlag};`

## Detailed Walkthrough

### Functions

#### `set_nonblocking()`

Function defined in src/fd.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

