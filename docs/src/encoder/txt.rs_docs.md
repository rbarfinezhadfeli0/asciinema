# Documentation: src/encoder/txt.rs
**File Path:** `src/encoder/txt.rs`
**File Size:** 2181 bytes (91 lines)
**Generated:** 2025-11-15T12:54:52.980321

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
use avt::util::TextCollector;

use crate::asciicast::{Event, EventData, Header};

pub struct TextEncoder {
    collector: Option<TextCollector>,
}

impl TextEncoder {
    pub fn new() -> Self {
        TextEncoder { collector: None }
    }
}

impl super::Encoder for TextEncoder {
    fn header(&mut self, header: &Header) -> Vec<u8> {
        let vt = avt::Vt::builder()
            .size(header.term_cols as usize, header.term_rows as usize)
            .scrollback_limit(100)
            .build();

        self.collector = Some(TextCollector::new(vt));

        Vec::new()
    }

    fn event(&mut self, event: Event) -> Vec<u8> {
        use EventData::*;

        match &event.data {
            Output(data) => text_lines_to_bytes(self.collector.as_mut().unwrap().feed_str(data)),

            Resize(cols, rows) => {
                text_lines_to_bytes(self.collector.as_mut().unwrap().resize(*cols, *rows))
            }

            _ => Vec::new(),
        }
    }

    fn flush(&mut self) -> Vec<u8> {
        text_lines_to_bytes(self.collector.take().unwrap().flush().iter())
    }
}

fn text_lines_to_bytes<S: AsRef<str>>(lines: impl Iterator<Item = S>) -> Vec<u8> {
    lines.fold(Vec::new(), |mut bytes, line| {
        bytes.extend_from_slice(line.as_ref().as_bytes());
        bytes.push(b'\n');

        bytes
    })
}

#[cfg(test)]
mod tests {
    use std::time::Duration;

    use super::TextEncoder;
    use crate::asciicast::{Event, Header};
    use crate::encoder::Encoder;

    #[test]
    fn encoder() {
        let mut enc = TextEncoder::new();

        let header = Header {
            term_cols: 3,
            term_rows: 1,
            ..Default::default()
        };

        assert!(enc.header(&header).is_empty());

        assert!(enc
            .event(Event::output(
                Duration::from_micros(0),
                "he\x1b[1mllo\r\n".to_owned()
            ))
            .is_empty());

        assert!(enc
            .event(Event::output(
                Duration::from_micros(1),
                "world\r\n".to_owned()
            ))
            .is_empty());

        assert_eq!(enc.flush(), "hello\nworld\n".as_bytes());
    }
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use avt::util::TextCollector;`
- `use crate::asciicast::{Event, EventData, Header};`
- `use EventData::*;`
- `use std::time::Duration;`
- `use super::TextEncoder;`
- `use crate::asciicast::{Event, Header};`
- `use crate::encoder::Encoder;`

## Detailed Walkthrough

### Functions

#### `new()`

Function defined in src/encoder/txt.rs

#### `header()`

Function defined in src/encoder/txt.rs

#### `event()`

Function defined in src/encoder/txt.rs

#### `flush()`

Function defined in src/encoder/txt.rs

#### `encoder()`

Function defined in src/encoder/txt.rs

### Structs

#### `TextEncoder`

Struct defined in src/encoder/txt.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

- ⚠️ Uses `.unwrap()` - may panic on errors

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

