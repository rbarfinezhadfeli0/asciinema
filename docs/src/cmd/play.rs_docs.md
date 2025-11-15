# Documentation: src/cmd/play.rs
**File Path:** `src/cmd/play.rs`
**File Size:** 1641 bytes (64 lines)
**Generated:** 2025-11-15T12:54:52.965825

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
use tokio::runtime::Runtime;

use crate::asciicast;
use crate::cli;
use crate::config::{self, Config};
use crate::player::{self, KeyBindings};
use crate::status;
use crate::util;

impl cli::Play {
    pub fn run(self) -> anyhow::Result<()> {
        let config = Config::new(None)?;
        let speed = self.speed.or(config.playback.speed).unwrap_or(1.0);
        let idle_time_limit = self.idle_time_limit.or(config.playback.idle_time_limit);
        let path = util::get_local_path(&self.file)?;
        let keys = get_key_bindings(&config.playback)?;
        let runtime = Runtime::new()?;

        status::info!("Replaying session from {}", self.file);

        let ended = loop {
            let recording = asciicast::open_from_path(&*path)?;

            let ended = runtime.block_on(player::play(
                recording,
                speed,
                idle_time_limit,
                self.pause_on_markers,
                &keys,
                self.resize,
            ))?;

            if !self.loop_ || !ended {
                break ended;
            }
        };

        if ended {
            status::info!("Playback ended");
        } else {
            status::info!("Playback interrupted");
        }

        Ok(())
    }
}

fn get_key_bindings(config: &config::Playback) -> anyhow::Result<KeyBindings> {
    let mut keys = KeyBindings::default();

    if let Some(key) = config.pause_key()? {
        keys.pause = key;
    }

    if let Some(key) = config.step_key()? {
        keys.step = key;
    }

    if let Some(key) = config.next_marker_key()? {
        keys.next_marker = key;
    }

    Ok(keys)
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use tokio::runtime::Runtime;`
- `use crate::asciicast;`
- `use crate::cli;`
- `use crate::config::{self, Config};`
- `use crate::player::{self, KeyBindings};`
- `use crate::status;`
- `use crate::util;`

## Detailed Walkthrough

### Functions

#### `run()`

Function defined in src/cmd/play.rs

#### `get_key_bindings()`

Function defined in src/cmd/play.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

