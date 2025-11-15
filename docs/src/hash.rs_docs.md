# Documentation: src/hash.rs
**File Path:** `src/hash.rs`
**File Size:** 876 bytes (36 lines)
**Generated:** 2025-11-15T12:54:52.934459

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
// This module implements FNV-1a hashing algorithm
// http://www.isthe.com/chongo/tech/comp/fnv/

const FNV_128_PRIME: u128 = 309485009821345068724781371; // 2^88 + 2^8 + 0x3b
const FNV_128_OFFSET_BASIS: u128 = 144066263297769815596495629667062367629;

pub fn fnv1a_128<D: AsRef<[u8]>>(data: D) -> u128 {
    let mut hash = FNV_128_OFFSET_BASIS;

    for byte in data.as_ref() {
        hash ^= *byte as u128;
        hash = hash.wrapping_mul(FNV_128_PRIME);
    }

    hash
}

#[cfg(test)]
mod tests {
    use super::fnv1a_128;

    #[test]
    fn digest() {
        assert_eq!(
            fnv1a_128("Hello World!"),
            0xd2d42892ede872031d2593366229c2d2
        );

        assert_eq!(
            fnv1a_128("Hello world!"),
            0x3c94fff9ede872031d95566a45770eb2
        );

        assert_eq!(fnv1a_128("🦄🌈"), 0xa25841ae4659905b36cb0d359fad39f);
    }
}

```

## High-Level Overview

This module implements FNV-1a hashing algorithm http://www.isthe.com/chongo/tech/comp/fnv/

**Language:** Rust

**Dependencies:**
- `use super::fnv1a_128;`

## Detailed Walkthrough

### Functions

#### `digest()`

Function defined in src/hash.rs

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

