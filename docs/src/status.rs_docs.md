# Documentation: src/status.rs
**File Path:** `src/status.rs`
**File Size:** 761 bytes (31 lines)
**Generated:** 2025-11-15T12:54:52.908640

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
use std::sync::atomic::{AtomicBool, Ordering::SeqCst};
static ENABLED: AtomicBool = AtomicBool::new(true);

pub fn disable() {
    ENABLED.store(false, SeqCst);
}

macro_rules! info {
    ($fmt:expr) => (crate::status::do_info(format!($fmt)));
    ($fmt:expr, $($arg:tt)*) => (crate::status::do_info(format!($fmt, $($arg)*)));
}

macro_rules! warning {
    ($fmt:expr) => (crate::status::do_warn(format!($fmt)));
    ($fmt:expr, $($arg:tt)*) => (crate::status::do_warn(format!($fmt, $($arg)*)));
}

pub fn do_info(message: String) {
    if ENABLED.load(SeqCst) {
        println!("::: {message}");
    }
}

pub fn do_warn(message: String) {
    if ENABLED.load(SeqCst) {
        eprintln!("!!! {message}");
    }
}

pub(crate) use info;
pub(crate) use warning;

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use std::sync::atomic::{AtomicBool, Ordering::SeqCst};`

## Detailed Walkthrough

### Functions

#### `disable()`

Function defined in src/status.rs

#### `do_info()`

Function defined in src/status.rs

#### `do_warn()`

Function defined in src/status.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

