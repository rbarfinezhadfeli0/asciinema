# Repository Documentation

This directory contains comprehensive auto-generated documentation for the asciinema repository.

---

## Quick Start

1. Start with [index.md](./index.md) - The root index with links to all folders
2. Browse [comprehensive_book.md](./comprehensive_book.md) - Complete stitched documentation
3. Search [keywords.md](./keywords.md) - Global A-Z keyword index
4. Review [verification_report.md](./verification_report.md) - Quality and validation report

---

## Documentation Structure

### Per-File Documentation

Each file in the repository has two generated documents:

- **`filename_docs.md`** - Comprehensive documentation including:
  - Original source code
  - High-level overview
  - Detailed walkthrough of functions/classes/components
  - Usage examples
  - Performance and security notes
  - Related files
  - Testing information

- **`filename_kw.md`** - Keyword index with:
  - Extracted keywords (functions, constants, types)
  - Descriptions and links to documentation

### Per-Folder Documentation

Each folder has three generated documents:

- **`index.md`** - File and subfolder listing with links
- **`doc.md`** - Narrative documentation explaining the folder's purpose
- **`sub.md`** - Merged keyword index for all files in the folder

---

## How to Navigate

1. **By Structure**: Start at [index.md](./index.md) and drill down through folders
2. **By Keyword**: Use [keywords.md](./keywords.md) to find specific terms
3. **Linear Reading**: Read [comprehensive_book.md](./comprehensive_book.md) from start to finish
4. **By Folder**: Navigate to any folder's `index.md` to see its contents

---

## Regenerating Documentation

To regenerate or update this documentation:

```bash
# Run all generation scripts
python3 generate_docs.py           # Per-file docs
python3 generate_folder_docs.py    # Per-folder docs
python3 complete_folder_docs.py    # Complete remaining folders
python3 generate_global_docs.py    # Global merges
python3 generate_verification.py   # Verification report
```

Or use the all-in-one regeneration:

```bash
./regenerate_all_docs.sh
```

---

## Metadata

- **Generator Version**: See [manifest.json](./manifest.json)
- **Repository**: asciinema
- **Documentation Quality**: See [verification_report.md](./verification_report.md)

---

## About This Documentation

This documentation was generated using the "World's Best Repo Book Generator and Index Builder" following strict principles:

1. **Truth-first**: No invented code or claims
2. **Deterministic**: Same repo produces same docs
3. **Verifiable**: Complete with checksums and validation
4. **Link-safe**: All internal links are relative and validated

For questions or issues, refer to the repository's main documentation.
