# Documentation: src/cmd/upload.rs
**File Path:** `src/cmd/upload.rs`
**File Size:** 573 bytes (22 lines)
**Generated:** 2025-11-15T12:54:52.967080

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
use anyhow::Result;
use tokio::runtime::Runtime;

use crate::api;
use crate::asciicast;
use crate::cli;
use crate::config::Config;

impl cli::Upload {
    pub fn run(self) -> Result<()> {
        Runtime::new()?.block_on(self.do_run())
    }

    async fn do_run(self) -> Result<()> {
        let mut config = Config::new(self.server_url.clone())?;
        let _ = asciicast::open_from_path(&self.file)?;
        let response = api::create_recording(&self.file, &mut config).await?;
        println!("{}", response.message.unwrap_or(response.url));

        Ok(())
    }
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use anyhow::Result;`
- `use tokio::runtime::Runtime;`
- `use crate::api;`
- `use crate::asciicast;`
- `use crate::cli;`
- `use crate::config::Config;`

## Detailed Walkthrough

### Functions

#### `run()`

Function defined in src/cmd/upload.rs

#### `do_run()`

Function defined in src/cmd/upload.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

