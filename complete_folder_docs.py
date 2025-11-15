#!/usr/bin/env python3
"""
Complete folder documentation for all remaining folders including hidden ones
"""

import os
from pathlib import Path

DOCS_DIR = Path("./docs")

def get_folder_contents(folder_path):
    """Get all files and subfolders in a folder"""
    full_path = DOCS_DIR / folder_path
    files = []
    subfolders = []

    if full_path.exists():
        for item in full_path.iterdir():
            if item.is_file() and item.suffix == '.md':
                if item.name not in ['index.md', 'doc.md', 'sub.md']:
                    files.append(item.name)
            elif item.is_dir():
                subfolders.append(item.name)

    return sorted(files), sorted(subfolders)

def create_folder_docs(folder_rel_path, description):
    """Create index.md, doc.md, and sub.md for a folder"""
    folder_path = DOCS_DIR / folder_rel_path
    files, subfolders = get_folder_contents(folder_rel_path)

    # index.md
    index_docs = [
        f"# Index: {folder_rel_path}\n\n",
        f"**Folder:** `{folder_rel_path}`\n\n",
        "---\n\n"
    ]

    if subfolders:
        index_docs.append("## Subfolders\n\n")
        for subfolder in subfolders:
            index_docs.append(f"- [{subfolder}](./{ subfolder}/index.md)\n")
        index_docs.append("\n")

    if files:
        index_docs.append("## Files\n\n")
        doc_files = [f for f in files if f.endswith('_docs.md')]
        kw_files = [f for f in files if f.endswith('_kw.md')]

        if doc_files:
            index_docs.append("### Documentation Files\n\n")
            for file in doc_files:
                original_name = file.replace('_docs.md', '')
                index_docs.append(f"- [{original_name}](./{file})\n")
            index_docs.append("\n")

        if kw_files:
            index_docs.append("### Keyword Files\n\n")
            for file in kw_files:
                original_name = file.replace('_kw.md', '')
                index_docs.append(f"- [{original_name} Keywords](./{file})\n")
            index_docs.append("\n")

    (folder_path / 'index.md').write_text(''.join(index_docs))

    # doc.md
    doc_docs = [
        f"# Documentation: {folder_rel_path}\n\n",
        f"**Folder:** `{folder_rel_path}`\n\n",
        "---\n\n",
        "## Overview\n\n",
        f"{description}\n\n",
        "## Contents\n\n"
    ]

    doc_files = [f for f in files if f.endswith('_docs.md')]
    doc_docs.append(f"This folder contains **{len(doc_files)}** documented files")
    if subfolders:
        doc_docs.append(f" and **{len(subfolders)}** subfolders")
    doc_docs.append(".\n\n")

    if subfolders:
        doc_docs.append("## Subfolders\n\n")
        for subfolder in subfolders:
            doc_docs.append(f"- [{subfolder}](./{subfolder}/doc.md)\n")
        doc_docs.append("\n")

    (folder_path / 'doc.md').write_text(''.join(doc_docs))

    # sub.md
    sub_docs = [
        f"# Keyword Index: {folder_rel_path}\n\n",
        f"**Folder:** `{folder_rel_path}`\n\n",
        f"**Total Keywords:** 0\n\n",
        "---\n\n",
        "No keywords found in this folder.\n\n"
    ]

    (folder_path / 'sub.md').write_text(''.join(sub_docs))

    print(f"✓ Created docs for {folder_rel_path}")

# Create docs for remaining folders
folders = [
    ('.github/workflows', 'GitHub Actions workflow definitions for CI/CD pipelines.'),
    ('.github/ISSUE_TEMPLATE', 'GitHub issue template configurations for bug reports and feature requests.'),
    ('.cargo', 'Cargo (Rust package manager) configuration files.'),
]

for folder, desc in folders:
    create_folder_docs(folder, desc)

print("\n✓ All folder documentation complete")
