# Documentation: src/encoder/raw.rs
**File Path:** `src/encoder/raw.rs`
**File Size:** 1843 bytes (76 lines)
**Generated:** 2025-11-15T12:54:52.981518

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
use crate::asciicast::{Event, EventData, Header};

pub struct RawEncoder;

impl RawEncoder {
    pub fn new() -> Self {
        RawEncoder
    }
}

impl super::Encoder for RawEncoder {
    fn header(&mut self, header: &Header) -> Vec<u8> {
        format!("\x1b[8;{};{}t", header.term_rows, header.term_cols).into_bytes()
    }

    fn event(&mut self, event: Event) -> Vec<u8> {
        if let EventData::Output(data) = event.data {
            data.into_bytes()
        } else {
            Vec::new()
        }
    }

    fn flush(&mut self) -> Vec<u8> {
        Vec::new()
    }
}

#[cfg(test)]
mod tests {
    use std::time::Duration;

    use super::RawEncoder;
    use crate::asciicast::{Event, Header};
    use crate::encoder::Encoder;

    #[test]
    fn encoder() {
        let mut enc = RawEncoder::new();

        let header = Header {
            term_cols: 100,
            term_rows: 50,
            ..Default::default()
        };

        assert_eq!(enc.header(&header), "\x1b[8;50;100t".as_bytes());

        assert_eq!(
            enc.event(Event::output(
                Duration::from_micros(0),
                "he\x1b[1mllo\r\n".to_owned()
            )),
            "he\x1b[1mllo\r\n".as_bytes()
        );

        assert_eq!(
            enc.event(Event::output(
                Duration::from_micros(1),
                "world\r\n".to_owned()
            )),
            "world\r\n".as_bytes()
        );

        assert!(enc
            .event(Event::input(Duration::from_micros(2), ".".to_owned()))
            .is_empty());
        assert!(enc
            .event(Event::resize(Duration::from_micros(3), (80, 24)))
            .is_empty());
        assert!(enc
            .event(Event::marker(Duration::from_micros(4), ".".to_owned()))
            .is_empty());
        assert!(enc.flush().is_empty());
    }
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use crate::asciicast::{Event, EventData, Header};`
- `use std::time::Duration;`
- `use super::RawEncoder;`
- `use crate::asciicast::{Event, Header};`
- `use crate::encoder::Encoder;`

## Detailed Walkthrough

### Functions

#### `new()`

Function defined in src/encoder/raw.rs

#### `header()`

Function defined in src/encoder/raw.rs

#### `event()`

Function defined in src/encoder/raw.rs

#### `flush()`

Function defined in src/encoder/raw.rs

#### `encoder()`

Function defined in src/encoder/raw.rs

### Structs

#### `RawEncoder`

Struct defined in src/encoder/raw.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

