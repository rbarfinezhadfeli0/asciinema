# Documentation: build.rs
**File Path:** `build.rs`
**File Size:** 979 bytes (35 lines)
**Generated:** 2025-11-15T12:54:52.864854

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
use clap::CommandFactory;
use clap::ValueEnum;
use std::env;
use std::fs::create_dir_all;
use std::path::Path;
use std::path::PathBuf;

mod cli {
    include!("src/cli.rs");
}

const ENV_KEY: &str = "ASCIINEMA_GEN_DIR";

fn main() -> std::io::Result<()> {
    if let Some(dir) = env::var_os(ENV_KEY).or(env::var_os("OUT_DIR")) {
        let mut cmd = cli::Cli::command();
        let base_dir = PathBuf::from(dir);

        let man_dir = Path::join(&base_dir, "man");
        create_dir_all(&man_dir)?;
        clap_mangen::generate_to(cmd.clone(), &man_dir)?;

        let completion_dir = Path::join(&base_dir, "completion");
        create_dir_all(&completion_dir)?;

        for shell in clap_complete::Shell::value_variants() {
            clap_complete::generate_to(*shell, &mut cmd, "asciinema", &completion_dir)?;
        }
    }

    println!("cargo:rustc-env=TARGET={}", env::var("TARGET").unwrap());
    println!("cargo:rerun-if-env-changed={ENV_KEY}");

    Ok(())
}

```

## High-Level Overview

This file is part of the repository.

**Language:** Rust

**Dependencies:**
- `use clap::CommandFactory;`
- `use clap::ValueEnum;`
- `use std::env;`
- `use std::fs::create_dir_all;`
- `use std::path::Path;`
- `use std::path::PathBuf;`

## Detailed Walkthrough

### Functions

#### `main()`

Function defined in build.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

- ⚠️ Uses `.unwrap()` - may panic on errors

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

