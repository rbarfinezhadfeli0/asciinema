# Documentation: Dockerfile
**File Path:** `Dockerfile`
**File Size:** 695 bytes (20 lines)
**Generated:** 2025-11-15T12:54:52.846861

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

```
ARG RUST_VERSION=1.90.0
FROM rust:${RUST_VERSION}-slim-trixie AS builder
WORKDIR /app

RUN --mount=type=bind,source=src,target=src \
    --mount=type=bind,source=assets,target=assets \
    --mount=type=bind,source=build.rs,target=build.rs \
    --mount=type=bind,source=Cargo.toml,target=Cargo.toml \
    --mount=type=bind,source=Cargo.lock,target=Cargo.lock \
    --mount=type=cache,target=/app/target/ \
    --mount=type=cache,target=/usr/local/cargo/registry/ \
    <<EOF
set -e
cargo build --locked --release
cp ./target/release/asciinema /usr/local/bin/
EOF

FROM debian:trixie-slim AS run
COPY --from=builder /usr/local/bin/asciinema /usr/local/bin
ENTRYPOINT ["/usr/local/bin/asciinema"]

```

## High-Level Overview

This file is part of the repository.

## Detailed Walkthrough

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

