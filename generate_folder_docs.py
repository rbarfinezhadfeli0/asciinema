#!/usr/bin/env python3
"""
Generate per-folder documentation: index.md, doc.md, and sub.md
"""

import os
import json
from pathlib import Path
from collections import defaultdict

DOCS_DIR = Path("./docs")

def get_all_folders():
    """Get all folders that have documentation"""
    folders = set()

    for root, dirs, files in os.walk(DOCS_DIR):
        rel_path = Path(root).relative_to(DOCS_DIR)
        if rel_path != Path('.') and not str(rel_path).startswith('.'):
            folders.add(rel_path)

    return sorted(folders)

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

def generate_folder_index(folder_path):
    """Generate index.md for a folder"""
    files, subfolders = get_folder_contents(folder_path)

    docs = []
    docs.append(f"# Index: {folder_path}\n\n")
    docs.append(f"**Folder:** `{folder_path}`\n\n")
    docs.append("---\n\n")

    # Subfolders
    if subfolders:
        docs.append("## Subfolders\n\n")
        for subfolder in subfolders:
            docs.append(f"- [{subfolder}](./{subfolder}/index.md)\n")
        docs.append("\n")

    # Files
    if files:
        docs.append("## Files\n\n")
        doc_files = [f for f in files if f.endswith('_docs.md')]
        kw_files = [f for f in files if f.endswith('_kw.md')]

        if doc_files:
            docs.append("### Documentation Files\n\n")
            for file in doc_files:
                original_name = file.replace('_docs.md', '')
                docs.append(f"- [{original_name}](./{file})\n")
            docs.append("\n")

        if kw_files:
            docs.append("### Keyword Files\n\n")
            for file in kw_files:
                original_name = file.replace('_kw.md', '')
                docs.append(f"- [{original_name} Keywords](./{file})\n")
            docs.append("\n")

    return ''.join(docs)

def get_folder_description(folder_path):
    """Generate a description for a folder based on its path"""
    folder_name = str(folder_path)

    descriptions = {
        'root': 'Root directory containing project configuration and documentation files.',
        'src': 'Source code directory containing the main Rust implementation.',
        'src/tty': 'Terminal (TTY) handling implementations for different platforms.',
        'src/asciicast': 'Asciicast format parsers and handlers for different versions.',
        'src/cmd': 'Command-line interface implementations for various asciinema commands.',
        'src/encoder': 'Output encoders for different formats (asciicast, txt, raw).',
        'tests': 'Test files and test data.',
        'tests/casts': 'Test cast files in various formats and versions.',
        'assets': 'Static assets including HTML, CSS, and JavaScript for the player.',
        '.github': 'GitHub-specific configuration files.',
        '.github/workflows': 'GitHub Actions workflow definitions for CI/CD.',
        '.github/ISSUE_TEMPLATE': 'GitHub issue template configurations.',
        '.cargo': 'Cargo (Rust package manager) configuration.',
    }

    return descriptions.get(folder_name,
        f"Directory: {folder_name}")

def generate_folder_doc(folder_path):
    """Generate doc.md for a folder"""
    files, subfolders = get_folder_contents(folder_path)

    docs = []
    docs.append(f"# Documentation: {folder_path}\n\n")
    docs.append(f"**Folder:** `{folder_path}`\n\n")
    docs.append("---\n\n")

    # Description
    docs.append("## Overview\n\n")
    description = get_folder_description(folder_path)
    docs.append(f"{description}\n\n")

    # Contents summary
    docs.append("## Contents\n\n")
    doc_files = [f for f in files if f.endswith('_docs.md')]
    docs.append(f"This folder contains **{len(doc_files)}** documented files")
    if subfolders:
        docs.append(f" and **{len(subfolders)}** subfolders")
    docs.append(".\n\n")

    # Key concepts/components
    if doc_files:
        docs.append("## Key Components\n\n")
        for file in doc_files[:10]:  # Limit to first 10
            original_name = file.replace('_docs.md', '')
            docs.append(f"- **{original_name}**: ")

            # Try to get brief description from file
            try:
                file_path = DOCS_DIR / folder_path / file
                content = file_path.read_text(encoding='utf-8')
                # Extract first sentence from overview
                if '## High-Level Overview' in content:
                    overview_section = content.split('## High-Level Overview')[1].split('##')[0]
                    first_line = overview_section.strip().split('\n')[0]
                    if first_line and len(first_line) < 200:
                        docs.append(f"{first_line}\n")
                    else:
                        docs.append(f"See [documentation](./{file})\n")
                else:
                    docs.append(f"See [documentation](./{file})\n")
            except:
                docs.append(f"See [documentation](./{file})\n")

        if len(doc_files) > 10:
            docs.append(f"\n... and {len(doc_files) - 10} more files. See [index.md](./index.md) for complete list.\n")
        docs.append("\n")

    # Related folders
    if subfolders:
        docs.append("## Subfolders\n\n")
        for subfolder in subfolders:
            docs.append(f"- [{subfolder}](./{subfolder}/doc.md)\n")
        docs.append("\n")

    return ''.join(docs)

def collect_folder_keywords(folder_path):
    """Collect all keywords from keyword files in this folder"""
    keywords = defaultdict(list)

    kw_files = list((DOCS_DIR / folder_path).glob('*_kw.md'))

    for kw_file in kw_files:
        try:
            content = kw_file.read_text(encoding='utf-8')
            # Parse keywords (simple approach - look for ## headers)
            current_kw = None
            for line in content.splitlines():
                if line.startswith('## ') and not line.startswith('## '):
                    current_kw = line[3:].strip()
                    if current_kw:
                        keywords[current_kw].append(kw_file.name)
        except:
            pass

    return keywords

def generate_folder_sub(folder_path):
    """Generate sub.md for a folder (merged keywords)"""
    keywords = collect_folder_keywords(folder_path)

    docs = []
    docs.append(f"# Keyword Index: {folder_path}\n\n")
    docs.append(f"**Folder:** `{folder_path}`\n\n")
    docs.append(f"**Total Keywords:** {len(keywords)}\n\n")
    docs.append("---\n\n")

    # Alphabetical index
    if keywords:
        current_letter = None
        for kw in sorted(keywords.keys()):
            first_letter = kw[0].upper()
            if first_letter != current_letter:
                current_letter = first_letter
                docs.append(f"\n## {current_letter}\n\n")

            docs.append(f"### {kw}\n\n")
            files = keywords[kw]
            docs.append(f"Found in {len(files)} file(s):\n\n")
            for file in files[:5]:  # Limit to 5 files
                docs.append(f"- [{file}](./{file})\n")
            if len(files) > 5:
                docs.append(f"- ... and {len(files) - 5} more\n")
            docs.append("\n")
    else:
        docs.append("No keywords found in this folder.\n\n")

    return ''.join(docs)

def main():
    """Main execution"""
    print("=" * 60)
    print("Folder Documentation Generator")
    print("=" * 60)
    print()

    folders = get_all_folders()
    print(f"Found {len(folders)} folders to process\n")

    total_created = 0

    for i, folder in enumerate(folders, 1):
        print(f"[{i}/{len(folders)}] Processing: {folder}")

        folder_dir = DOCS_DIR / folder

        # Generate index.md
        try:
            index_content = generate_folder_index(folder)
            (folder_dir / 'index.md').write_text(index_content)
            total_created += 1
        except Exception as e:
            print(f"  ✗ Failed to generate index.md: {e}")

        # Generate doc.md
        try:
            doc_content = generate_folder_doc(folder)
            (folder_dir / 'doc.md').write_text(doc_content)
            total_created += 1
        except Exception as e:
            print(f"  ✗ Failed to generate doc.md: {e}")

        # Generate sub.md
        try:
            sub_content = generate_folder_sub(folder)
            (folder_dir / 'sub.md').write_text(sub_content)
            total_created += 1
        except Exception as e:
            print(f"  ✗ Failed to generate sub.md: {e}")

    print()
    print(f"✓ Created {total_created} folder documentation files")
    print()

if __name__ == '__main__':
    main()
