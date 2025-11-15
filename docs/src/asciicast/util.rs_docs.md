# Documentation: src/asciicast/util.rs
**File Path:** `src/asciicast/util.rs`
**File Size:** 1111 bytes (41 lines)
**Generated:** 2025-11-15T12:54:52.964744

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

use anyhow::Result;
use serde::{Deserialize, Deserializer};

pub fn deserialize_time<'de, D>(deserializer: D) -> Result<Duration, D::Error>
where
    D: Deserializer<'de>,
{
    use serde::de::Error;

    let value: serde_json::Value = Deserialize::deserialize(deserializer)?;

    let number = value
        .as_f64()
        .map(|v| v.to_string())
        .ok_or(Error::custom("expected number"))?;

    let parts: Vec<&str> = number.split('.').collect();

    match parts.as_slice() {
        [left, right] => {
            let secs: u64 = left.parse().map_err(Error::custom)?;
            let right = right.trim();

            let micros: u64 = format!("{:0<6}", &right[..(6.min(right.len()))])
                .parse()
                .map_err(Error::custom)?;

            Ok(Duration::from_micros(secs * 1_000_000 + micros))
        }

        [number] => {
            let secs: u64 = number.parse().map_err(Error::custom)?;

            Ok(Duration::from_micros(secs * 1_000_000))
        }

        _ => Err(Error::custom(format!("invalid time format: {value}"))),
    }
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use std::time::Duration;`
- `use anyhow::Result;`
- `use serde::{Deserialize, Deserializer};`
- `use serde::de::Error;`

## Detailed Walkthrough

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

