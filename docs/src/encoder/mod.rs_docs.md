# Documentation: src/encoder/mod.rs
**File Path:** `src/encoder/mod.rs`
**File Size:** 896 bytes (37 lines)
**Generated:** 2025-11-15T12:54:52.979167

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
mod asciicast;
mod raw;
mod txt;

use std::fs::File;
use std::io::Write;

use anyhow::Result;

use crate::asciicast::{Event, Header};
pub use asciicast::{AsciicastV2Encoder, AsciicastV3Encoder};
pub use raw::RawEncoder;
pub use txt::TextEncoder;

pub trait Encoder {
    fn header(&mut self, header: &Header) -> Vec<u8>;
    fn event(&mut self, event: Event) -> Vec<u8>;
    fn flush(&mut self) -> Vec<u8>;
}

pub trait EncoderExt {
    fn encode_to_file(&mut self, cast: crate::asciicast::Asciicast, file: &mut File) -> Result<()>;
}

impl<E: Encoder + ?Sized> EncoderExt for E {
    fn encode_to_file(&mut self, cast: crate::asciicast::Asciicast, file: &mut File) -> Result<()> {
        file.write_all(&self.header(&cast.header))?;

        for event in cast.events {
            file.write_all(&self.event(event?))?;
        }

        file.write_all(&self.flush())?;

        Ok(())
    }
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use std::fs::File;`
- `use std::io::Write;`
- `use anyhow::Result;`
- `use crate::asciicast::{Event, Header};`

## Detailed Walkthrough

### Functions

#### `header()`

Function defined in src/encoder/mod.rs

#### `event()`

Function defined in src/encoder/mod.rs

#### `flush()`

Function defined in src/encoder/mod.rs

#### `encode_to_file()`

Function defined in src/encoder/mod.rs

#### `encode_to_file()`

Function defined in src/encoder/mod.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

