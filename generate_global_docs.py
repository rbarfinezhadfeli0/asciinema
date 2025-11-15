#!/usr/bin/env python3
"""
Generate global documentation: keywords.md, index.md, and comprehensive_book.md
"""

import os
from pathlib import Path
from collections import defaultdict
import json

DOCS_DIR = Path("./docs")

def collect_all_keywords():
    """Collect all keywords from all keyword files"""
    print("Collecting keywords from all files...")
    keywords = defaultdict(list)

    for kw_file in DOCS_DIR.rglob('*_kw.md'):
        rel_path = kw_file.relative_to(DOCS_DIR)
        try:
            content = kw_file.read_text(encoding='utf-8')
            # Parse keywords (look for ## headers)
            for line in content.splitlines():
                if line.startswith('## ') and len(line) > 3:
                    kw = line[3:].strip()
                    if kw and not line.startswith('## '):
                        keywords[kw].append(str(rel_path))
        except:
            pass

    print(f"  Found {len(keywords)} unique keywords")
    return keywords

def generate_keywords_md():
    """Generate global keywords.md"""
    print("Generating keywords.md...")
    keywords = collect_all_keywords()

    docs = []
    docs.append("# Global Keyword Index\n\n")
    docs.append(f"**Total Unique Keywords:** {len(keywords)}\n\n")
    docs.append("This is a comprehensive A-Z index of all keywords found across the repository.\n\n")
    docs.append("---\n\n")

    # Alphabetical sections
    current_letter = None
    for kw in sorted(keywords.keys()):
        first_letter = kw[0].upper() if kw else 'Z'
        if first_letter != current_letter:
            current_letter = first_letter
            docs.append(f"\n## {current_letter}\n\n")

        docs.append(f"### {kw}\n\n")
        files = sorted(set(keywords[kw]))
        docs.append(f"Found in {len(files)} file(s):\n\n")
        for file in files[:10]:  # Limit to 10 files
            docs.append(f"- [{file}](./{file})\n")
        if len(files) > 10:
            docs.append(f"- ... and {len(files) - 10} more\n")
        docs.append("\n")

    content = ''.join(docs)
    (DOCS_DIR / 'keywords.md').write_text(content)
    print(f"  ✓ Created keywords.md ({len(content)} bytes)")
    return len(content)

def get_all_folders():
    """Get all folders with documentation"""
    folders = []
    for item in sorted(DOCS_DIR.iterdir()):
        if item.is_dir() and not item.name.startswith('.'):
            folders.append(item.name)

    # Also include hidden folders
    for hidden in ['.github', '.cargo']:
        if (DOCS_DIR / hidden).exists():
            folders.append(hidden)

    return sorted(folders)

def generate_index_md():
    """Generate root index.md"""
    print("Generating index.md...")
    folders = get_all_folders()

    docs = []
    docs.append("# Repository Documentation Index\n\n")
    docs.append("**Repository:** asciinema\n\n")
    docs.append("This is the root index for all generated documentation.\n\n")
    docs.append("---\n\n")

    docs.append("## Quick Links\n\n")
    docs.append("- [Comprehensive Book](./comprehensive_book.md) - Complete stitched documentation\n")
    docs.append("- [Global Keyword Index](./keywords.md) - A-Z index of all keywords\n")
    docs.append("- [Verification Report](./verification_report.md) - Documentation validation results\n")
    docs.append("- [Manifest](./manifest.json) - Generation metadata\n")
    docs.append("\n---\n\n")

    docs.append("## Folder Documentation\n\n")
    for folder in folders:
        if folder != 'manifest.json':
            docs.append(f"### {folder}\n\n")
            index_path = f"./{folder}/index.md"
            doc_path = f"./{folder}/doc.md"
            docs.append(f"- [Index]({index_path})\n")
            docs.append(f"- [Documentation]({doc_path})\n")
            docs.append("\n")

    content = ''.join(docs)
    (DOCS_DIR / 'index.md').write_text(content)
    print(f"  ✓ Created index.md ({len(content)} bytes)")
    return len(content)

def generate_comprehensive_book():
    """Generate comprehensive_book.md"""
    print("Generating comprehensive_book.md...")

    docs = []

    # Title and introduction
    docs.append("# Comprehensive Repository Documentation Book\n\n")
    docs.append("**Repository:** asciinema\n\n")
    docs.append("This comprehensive book contains all documentation generated from the repository, ")
    docs.append("organized by folders and files.\n\n")
    docs.append("---\n\n")

    # Table of contents
    docs.append("## Table of Contents\n\n")
    docs.append("1. [Introduction](#introduction)\n")
    docs.append("2. [Repository Structure](#repository-structure)\n")
    docs.append("3. [Folder Documentation](#folder-documentation)\n")
    docs.append("4. [File Summaries](#file-summaries)\n")
    docs.append("\n---\n\n")

    # Introduction
    docs.append("# Introduction\n\n")
    docs.append("This book provides comprehensive documentation for the asciinema repository. ")
    docs.append("asciinema is a terminal session recorder and the best companion of asciinema.org.\n\n")

    # Try to get info from README
    try:
        readme_path = DOCS_DIR / 'root' / 'README.md_docs.md'
        if readme_path.exists():
            readme_content = readme_path.read_text(encoding='utf-8')
            # Extract high-level overview
            if '## High-Level Overview' in readme_content:
                overview = readme_content.split('## High-Level Overview')[1].split('##')[0]
                docs.append("## Project Overview\n\n")
                docs.append(overview)
                docs.append("\n")
    except:
        pass

    docs.append("---\n\n")

    # Repository structure
    docs.append("# Repository Structure\n\n")
    folders = get_all_folders()
    for folder in folders:
        docs.append(f"- **{folder}**/\n")

    docs.append("\n---\n\n")

    # Folder documentation chapters
    docs.append("# Folder Documentation\n\n")
    docs.append("The following sections provide detailed documentation for each folder in the repository.\n\n")

    for folder in folders:
        docs.append(f"\n## Chapter: {folder}\n\n")

        # Include the folder's doc.md content
        doc_path = DOCS_DIR / folder / 'doc.md'
        if doc_path.exists():
            try:
                folder_doc = doc_path.read_text(encoding='utf-8')
                # Remove the title line and add content
                lines = folder_doc.splitlines()
                content_lines = [l for l in lines[1:] if not l.startswith('**Folder:**')]
                docs.append('\n'.join(content_lines))
                docs.append("\n\n")
            except:
                docs.append(f"See [folder documentation](./{folder}/doc.md)\n\n")
        else:
            docs.append(f"Documentation not available for {folder}\n\n")

        docs.append("---\n\n")

    # File summaries
    docs.append("# File Summaries\n\n")
    docs.append("This section provides brief summaries of all files in the repository.\n\n")

    # Collect all doc files
    doc_files = sorted(DOCS_DIR.rglob('*_docs.md'))
    current_folder = None

    for doc_file in doc_files:
        rel_path = doc_file.relative_to(DOCS_DIR)
        folder = rel_path.parent

        if folder != current_folder:
            current_folder = folder
            docs.append(f"\n## Files in {folder}\n\n")

        # Get filename
        filename = doc_file.name.replace('_docs.md', '')
        docs.append(f"### {filename}\n\n")

        # Try to extract brief summary
        try:
            content = doc_file.read_text(encoding='utf-8')
            if '## High-Level Overview' in content:
                overview = content.split('## High-Level Overview')[1].split('##')[0]
                # Get first 2-3 sentences
                sentences = overview.strip().split('.')[:3]
                summary = '.'.join(sentences) + '.'
                if len(summary) < 500:
                    docs.append(f"{summary}\n\n")
                else:
                    docs.append(f"See [full documentation](./{rel_path})\n\n")
            else:
                docs.append(f"See [full documentation](./{rel_path})\n\n")
        except:
            docs.append(f"See [full documentation](./{rel_path})\n\n")

    docs.append("\n---\n\n")
    docs.append("# End of Documentation\n\n")
    docs.append("For more detailed information, please refer to individual file documentation.\n")

    content = ''.join(docs)
    (DOCS_DIR / 'comprehensive_book.md').write_text(content)
    print(f"  ✓ Created comprehensive_book.md ({len(content)} bytes)")
    return len(content)

def main():
    """Main execution"""
    print("=" * 60)
    print("Global Documentation Generator")
    print("=" * 60)
    print()

    total_bytes = 0

    # Generate keywords.md
    total_bytes += generate_keywords_md()

    # Generate index.md
    total_bytes += generate_index_md()

    # Generate comprehensive_book.md
    total_bytes += generate_comprehensive_book()

    print()
    print(f"✓ Generated all global documentation ({total_bytes:,} bytes)")
    print()

if __name__ == '__main__':
    main()
