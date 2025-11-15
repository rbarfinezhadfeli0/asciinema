# Documentation: src/file_writer.rs
**File Path:** `src/file_writer.rs`
**File Size:** 3397 bytes (115 lines)
**Generated:** 2025-11-15T12:54:52.941851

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
use std::time::UNIX_EPOCH;

use async_trait::async_trait;
use tokio::io::{self, AsyncWrite, AsyncWriteExt};

use crate::asciicast;
use crate::encoder::Encoder;
use crate::notifier::Notifier;
use crate::session::{self, Metadata};

pub struct FileWriter {
    writer: Box<dyn AsyncWrite + Send + Unpin>,
    encoder: Box<dyn Encoder + Send>,
    notifier: Box<dyn Notifier>,
    metadata: Metadata,
}

pub struct LiveFileWriter {
    writer: Box<dyn AsyncWrite + Send + Unpin>,
    encoder: Box<dyn Encoder + Send>,
    notifier: Box<dyn Notifier>,
}

impl FileWriter {
    pub fn new(
        writer: Box<dyn AsyncWrite + Send + Unpin>,
        encoder: Box<dyn Encoder + Send>,
        notifier: Box<dyn Notifier>,
        metadata: Metadata,
    ) -> Self {
        FileWriter {
            writer,
            encoder,
            notifier,
            metadata,
        }
    }

    pub async fn start(mut self) -> io::Result<LiveFileWriter> {
        let timestamp = self
            .metadata
            .time
            .duration_since(UNIX_EPOCH)
            .unwrap()
            .as_secs();

        let header = asciicast::Header {
            term_cols: self.metadata.term.size.0,
            term_rows: self.metadata.term.size.1,
            term_type: self.metadata.term.type_.clone(),
            term_version: self.metadata.term.version.clone(),
            term_theme: self.metadata.term.theme.clone(),
            timestamp: Some(timestamp),
            idle_time_limit: self.metadata.idle_time_limit,
            command: self.metadata.command.as_ref().cloned(),
            title: self.metadata.title.as_ref().cloned(),
            env: Some(self.metadata.env.clone()),
        };

        if let Err(e) = self.writer.write_all(&self.encoder.header(&header)).await {
            let _ = self
                .notifier
                .notify("Write error, session won't be recorded".to_owned())
                .await;

            return Err(e);
        }

        Ok(LiveFileWriter {
            writer: self.writer,
            encoder: self.encoder,
            notifier: self.notifier,
        })
    }
}

#[async_trait]
impl session::Output for LiveFileWriter {
    async fn event(&mut self, event: session::Event) -> io::Result<()> {
        match self
            .writer
            .write_all(&self.encoder.event(event.into()))
            .await
        {
            Ok(_) => Ok(()),

            Err(e) => {
                let _ = self
                    .notifier
                    .notify("Write error, recording suspended".to_owned())
                    .await;

                Err(e)
            }
        }
    }

    async fn flush(&mut self) -> io::Result<()> {
        self.writer.write_all(&self.encoder.flush()).await
    }
}

impl From<session::Event> for asciicast::Event {
    fn from(event: session::Event) -> Self {
        match event {
            session::Event::Output(time, text) => asciicast::Event::output(time, text),
            session::Event::Input(time, text) => asciicast::Event::input(time, text),
            session::Event::Resize(time, tty_size) => {
                asciicast::Event::resize(time, tty_size.into())
            }
            session::Event::Marker(time, label) => asciicast::Event::marker(time, label),
            session::Event::Exit(time, status) => asciicast::Event::exit(time, status),
        }
    }
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use std::time::UNIX_EPOCH;`
- `use async_trait::async_trait;`
- `use tokio::io::{self, AsyncWrite, AsyncWriteExt};`
- `use crate::asciicast;`
- `use crate::encoder::Encoder;`
- `use crate::notifier::Notifier;`
- `use crate::session::{self, Metadata};`

## Detailed Walkthrough

### Functions

#### `new()`

Function defined in src/file_writer.rs

#### `start()`

Function defined in src/file_writer.rs

#### `event()`

Function defined in src/file_writer.rs

#### `flush()`

Function defined in src/file_writer.rs

#### `from()`

Function defined in src/file_writer.rs

### Structs

#### `FileWriter`

Struct defined in src/file_writer.rs

#### `LiveFileWriter`

Struct defined in src/file_writer.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

- ⚠️ Uses `.unwrap()` - may panic on errors

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

