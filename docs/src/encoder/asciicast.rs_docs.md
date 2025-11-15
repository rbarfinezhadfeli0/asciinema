# Documentation: src/encoder/asciicast.rs
**File Path:** `src/encoder/asciicast.rs`
**File Size:** 1575 bytes (69 lines)
**Generated:** 2025-11-15T12:54:52.978106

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
use std::time::Duration;

use crate::asciicast::{Event, Header, V2Encoder, V3Encoder};

pub struct AsciicastV2Encoder {
    inner: V2Encoder,
    append: bool,
}

impl AsciicastV2Encoder {
    pub fn new(append: bool, time_offset: Duration) -> Self {
        let inner = V2Encoder::new(time_offset);

        Self { inner, append }
    }
}

impl super::Encoder for AsciicastV2Encoder {
    fn header(&mut self, header: &Header) -> Vec<u8> {
        if self.append {
            let size = (header.term_cols, header.term_rows);
            self.inner
                .event(&Event::resize(Duration::from_micros(0), size))
        } else {
            self.inner.header(header)
        }
    }

    fn event(&mut self, event: Event) -> Vec<u8> {
        self.inner.event(&event)
    }

    fn flush(&mut self) -> Vec<u8> {
        Vec::new()
    }
}

pub struct AsciicastV3Encoder {
    inner: V3Encoder,
    append: bool,
}

impl AsciicastV3Encoder {
    pub fn new(append: bool) -> Self {
        let inner = V3Encoder::new();

        Self { inner, append }
    }
}

impl super::Encoder for AsciicastV3Encoder {
    fn header(&mut self, header: &Header) -> Vec<u8> {
        if self.append {
            let size = (header.term_cols, header.term_rows);
            self.inner
                .event(&Event::resize(Duration::from_micros(0), size))
        } else {
            self.inner.header(header)
        }
    }

    fn event(&mut self, event: Event) -> Vec<u8> {
        self.inner.event(&event)
    }

    fn flush(&mut self) -> Vec<u8> {
        Vec::new()
    }
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use std::time::Duration;`
- `use crate::asciicast::{Event, Header, V2Encoder, V3Encoder};`

## Detailed Walkthrough

### Functions

#### `new()`

Function defined in src/encoder/asciicast.rs

#### `header()`

Function defined in src/encoder/asciicast.rs

#### `event()`

Function defined in src/encoder/asciicast.rs

#### `flush()`

Function defined in src/encoder/asciicast.rs

#### `new()`

Function defined in src/encoder/asciicast.rs

#### `header()`

Function defined in src/encoder/asciicast.rs

#### `event()`

Function defined in src/encoder/asciicast.rs

#### `flush()`

Function defined in src/encoder/asciicast.rs

### Structs

#### `AsciicastV2Encoder`

Struct defined in src/encoder/asciicast.rs

#### `AsciicastV3Encoder`

Struct defined in src/encoder/asciicast.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

