# Documentation: generate_docs.py
**File Path:** `generate_docs.py`
**File Size:** 14961 bytes (447 lines)
**Generated:** 2025-11-15T12:54:52.849690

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

```python
#!/usr/bin/env python3
"""
World's Best Repo Book Generator and Index Builder
Processes a repository and generates comprehensive documentation.
"""

import os
import sys
import json
import hashlib
import re
import mimetypes
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# Configuration
DOCS_DIR = Path("./docs")
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB
BINARY_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.ico', '.pdf', '.zip', '.tar', '.gz', '.exe', '.bin', '.so', '.dylib', '.wasm'}
GENERATOR_VERSION = "1.0.0"

# Global state
file_map = []
progress_log = []
errors = []
total_bytes_written = 0
docs_created = 0

def get_repo_fingerprint():
    """Get git commit SHA or fallback to file list hash"""
    try:
        import subprocess
        result = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True)
        if result.returncode == 0:
            return result.stdout.strip()
    except:
        pass

    # Fallback: hash of file list
    files = sorted(Path('.').rglob('*'))
    file_list = '\n'.join(str(f) for f in files if f.is_file())
    return hashlib.sha256(file_list.encode()).hexdigest()

def get_repo_source():
    """Get repository source URL"""
    try:
        import subprocess
        result = subprocess.run(['git', 'remote', 'get-url', 'origin'], capture_output=True, text=True)
        if result.returncode == 0:
            return result.stdout.strip()
    except:
        pass
    return str(Path.cwd())

def classify_file(filepath):
    """Classify file as text, binary, or large"""
    try:
        size = filepath.stat().st_size
        ext = filepath.suffix.lower()

        if ext in BINARY_EXTENSIONS:
            return 'binary', size

        if size > MAX_FILE_SIZE:
            return 'large', size

        # Try to read as text
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                f.read(1024)  # Sample read
            return 'text', size
        except:
            return 'binary', size
    except Exception as e:
        return 'error', 0

def scan_repository():
    """Scan repository and classify all files"""
    print("📂 Scanning repository...")
    files = []

    for root, dirs, filenames in os.walk('.'):
        # Skip .git, docs, and target directories
        dirs[:] = [d for d in dirs if d not in {'.git', 'docs', 'target'}]

        for filename in filenames:
            filepath = Path(root) / filename
            rel_path = filepath.relative_to('.')
            file_type, size = classify_file(filepath)

            files.append({
                'path': str(rel_path),
                'type': file_type,
                'size': size,
                'extension': filepath.suffix
            })

    print(f"✓ Found {len(files)} files")
    return files

def extract_keywords_from_content(content, filepath):
    """Extract keywords from file content"""
    keywords = {}

    # Extract function/method names
    func_pattern = r'\b(?:fn|function|def|class|interface|trait|struct|enum)\s+(\w+)'
    for match in re.finditer(func_pattern, content):
        kw = match.group(1)
        if kw not in keywords:
            keywords[kw] = {
                'type': 'identifier',
                'description': f'Defined in {filepath}',
                'occurrences': []
            }

    # Extract constants and types
    const_pattern = r'\b(?:const|let|var|static|type)\s+([A-Z_][A-Z0-9_]*)\b'
    for match in re.finditer(const_pattern, content):
        kw = match.group(1)
        if kw not in keywords:
            keywords[kw] = {
                'type': 'constant',
                'description': f'Constant defined in {filepath}',
                'occurrences': []
            }

    # Extract important words (capitalized, technical terms)
    word_pattern = r'\b[A-Z][a-z]+(?:[A-Z][a-z]+)+\b'
    for match in re.finditer(word_pattern, content):
        kw = match.group(0)
        if kw not in keywords and len(kw) > 3:
            keywords[kw] = {
                'type': 'term',
                'description': f'Term found in {filepath}',
                'occurrences': []
            }

    return keywords

def generate_file_docs(filepath, content):
    """Generate comprehensive documentation for a single file"""
    docs = []

    # Header
    docs.append(f"# Documentation: {filepath}\n")
    docs.append(f"**File Path:** `{filepath}`\n")
    docs.append(f"**File Size:** {len(content)} bytes ({len(content.splitlines())} lines)\n")
    docs.append(f"**Generated:** {datetime.now().isoformat()}\n")
    docs.append("\n---\n\n")

    # Table of Contents
    docs.append("## Table of Contents\n")
    docs.append("1. [Original Source](#original-source)\n")
    docs.append("2. [High-Level Overview](#high-level-overview)\n")
    docs.append("3. [Detailed Walkthrough](#detailed-walkthrough)\n")
    docs.append("4. [Usage Examples](#usage-examples)\n")
    docs.append("5. [Performance & Security](#performance--security)\n")
    docs.append("6. [Related Files](#related-files)\n")
    docs.append("7. [Testing](#testing)\n")
    docs.append("\n---\n\n")

    # Original Source
    docs.append("## Original Source\n\n")
    ext = Path(filepath).suffix
    lang_map = {'.rs': 'rust', '.py': 'python', '.js': 'javascript', '.sh': 'bash',
                '.yml': 'yaml', '.toml': 'toml', '.md': 'markdown', '.json': 'json'}
    lang = lang_map.get(ext, '')
    docs.append(f"```{lang}\n{content}\n```\n\n")

    # High-level overview
    docs.append("## High-Level Overview\n\n")
    lines = content.splitlines()

    # Try to extract file-level comments
    file_description = "This file is part of the repository."
    if lines and lines[0].startswith(('///', '//', '#', '/*')):
        comments = []
        for line in lines[:20]:
            if line.startswith(('///', '//', '#')):
                comments.append(line.lstrip('/#').strip())
            elif line.strip().startswith('*') and not line.strip().startswith('*/'):
                comments.append(line.lstrip('*').strip())
            elif line.strip():
                break
        if comments:
            file_description = ' '.join(comments)

    docs.append(f"{file_description}\n\n")

    # Detect file type and purpose
    if '.rs' in ext:
        docs.append("**Language:** Rust\n\n")
        # Find use statements
        use_statements = [l for l in lines if l.strip().startswith('use ')]
        if use_statements:
            docs.append("**Dependencies:**\n")
            for use in use_statements[:10]:
                docs.append(f"- `{use.strip()}`\n")
            docs.append("\n")
    elif '.py' in ext:
        docs.append("**Language:** Python\n\n")
    elif '.toml' in ext:
        docs.append("**Type:** Configuration file (TOML)\n\n")
    elif '.yml' in ext or '.yaml' in ext:
        docs.append("**Type:** Configuration file (YAML)\n\n")
    elif '.md' in ext:
        docs.append("**Type:** Documentation (Markdown)\n\n")

    # Detailed walkthrough
    docs.append("## Detailed Walkthrough\n\n")

    if '.rs' in ext:
        # Find functions
        functions = re.findall(r'(?:pub\s+)?fn\s+(\w+)\s*\([^)]*\)', content)
        if functions:
            docs.append("### Functions\n\n")
            for func in functions:
                docs.append(f"#### `{func}()`\n\n")
                # Try to find the function implementation
                func_pattern = rf'fn\s+{re.escape(func)}\s*\([^)]*\)\s*(?:->\s*[^{{]+)?\s*{{'
                match = re.search(func_pattern, content)
                if match:
                    start_idx = match.start()
                    # Find function comment
                    lines_before = content[:start_idx].splitlines()
                    comments = []
                    for line in reversed(lines_before[-5:]):
                        if line.strip().startswith('///'):
                            comments.insert(0, line.strip().lstrip('/').strip())
                        elif line.strip():
                            break
                    if comments:
                        docs.append(' '.join(comments) + "\n\n")
                    else:
                        docs.append(f"Function defined in {filepath}\n\n")

        # Find structs
        structs = re.findall(r'(?:pub\s+)?struct\s+(\w+)', content)
        if structs:
            docs.append("### Structs\n\n")
            for struct in structs:
                docs.append(f"#### `{struct}`\n\n")
                docs.append(f"Struct defined in {filepath}\n\n")

        # Find enums
        enums = re.findall(r'(?:pub\s+)?enum\s+(\w+)', content)
        if enums:
            docs.append("### Enums\n\n")
            for enum in enums:
                docs.append(f"#### `{enum}`\n\n")
                docs.append(f"Enum defined in {filepath}\n\n")

    # Usage examples
    docs.append("## Usage Examples\n\n")
    docs.append(f"This file can be imported and used within the project. ")
    docs.append(f"See the source code above for specific implementation details.\n\n")

    # Performance & Security
    docs.append("## Performance & Security\n\n")
    security_notes = []

    # Check for common patterns
    if 'unsafe' in content:
        security_notes.append("⚠️ Contains `unsafe` code blocks - requires careful review")
    if 'unwrap()' in content:
        security_notes.append("⚠️ Uses `.unwrap()` - may panic on errors")
    if 'password' in content.lower() or 'secret' in content.lower():
        security_notes.append("🔒 Handles sensitive data - ensure proper security measures")
    if 'TODO' in content or 'FIXME' in content:
        security_notes.append("📝 Contains TODO/FIXME comments - incomplete implementation")

    if security_notes:
        for note in security_notes:
            docs.append(f"- {note}\n")
    else:
        docs.append("No specific security concerns identified in automated analysis.\n")
    docs.append("\n")

    # Related files
    docs.append("## Related Files\n\n")
    docs.append("Related files will be identified during the repository analysis.\n\n")

    # Testing
    docs.append("## Testing\n\n")
    docs.append("See the project's test suite for testing this component.\n\n")

    return ''.join(docs)

def generate_file_keywords(filepath, content):
    """Generate keyword index for a file"""
    keywords = extract_keywords_from_content(content, filepath)

    docs = []
    docs.append(f"# Keywords: {filepath}\n\n")
    docs.append(f"**Total Keywords:** {len(keywords)}\n\n")
    docs.append("---\n\n")

    # Sort keywords alphabetically
    for kw in sorted(keywords.keys()):
        info = keywords[kw]
        docs.append(f"## {kw}\n\n")
        docs.append(f"**Type:** {info['type']}\n\n")
        docs.append(f"**Description:** {info['description']}\n\n")
        docs.append(f"**File:** [{filepath}](./{Path(filepath).name}_docs.md)\n\n")
        docs.append("---\n\n")

    return ''.join(docs), keywords

def ensure_dir(path):
    """Ensure directory exists"""
    path.mkdir(parents=True, exist_ok=True)

def process_file(file_info):
    """Process a single file and generate documentation"""
    global docs_created, total_bytes_written, errors

    filepath = Path(file_info['path'])
    file_type = file_info['type']

    print(f"  Processing: {filepath}")

    # Create output directory
    if filepath.parent == Path('.'):
        output_dir = DOCS_DIR / "root"
    else:
        output_dir = DOCS_DIR / filepath.parent
    ensure_dir(output_dir)

    # Handle binary files
    if file_type == 'binary':
        docs_content = f"""# Binary File: {filepath}

**File Path:** `{filepath}`
**File Size:** {file_info['size']} bytes
**Type:** Binary file
**Extension:** {file_info['extension']}

This is a binary file and cannot be processed as text.
"""
        output_file = output_dir / f"{filepath.name}_docs.md"
        output_file.write_text(docs_content)
        total_bytes_written += len(docs_content)
        docs_created += 1
        return

    # Handle text files
    try:
        content = filepath.read_text(encoding='utf-8')
    except Exception as e:
        errors.append(f"Failed to read {filepath}: {e}")
        return

    # Generate _docs.md
    try:
        docs_content = generate_file_docs(str(filepath), content)
        output_file = output_dir / f"{filepath.name}_docs.md"
        output_file.write_text(docs_content)
        total_bytes_written += len(docs_content)
        docs_created += 1
    except Exception as e:
        errors.append(f"Failed to generate docs for {filepath}: {e}")

    # Generate _kw.md
    try:
        kw_content, keywords = generate_file_keywords(str(filepath), content)
        output_file = output_dir / f"{filepath.name}_kw.md"
        output_file.write_text(kw_content)
        total_bytes_written += len(kw_content)
        docs_created += 1
    except Exception as e:
        errors.append(f"Failed to generate keywords for {filepath}: {e}")

def main():
    """Main execution"""
    global file_map

    print("=" * 60)
    print("World's Best Repo Book Generator and Index Builder")
    print("=" * 60)
    print()

    # Step 1: Bootstrap
    print("STEP 1: BOOTSTRAP")
    print("-" * 60)
    repo_fingerprint = get_repo_fingerprint()
    repo_source = get_repo_source()
    print(f"Repository: {repo_source}")
    print(f"Fingerprint: {repo_fingerprint}")
    print()

    # Step 2: Scan
    print("STEP 2: SCAN")
    print("-" * 60)
    file_map = scan_repository()
    print()

    # Create initial manifest
    ensure_dir(DOCS_DIR)
    manifest = {
        "generator_version": GENERATOR_VERSION,
        "repo_source": repo_source,
        "repo_fingerprint": repo_fingerprint,
        "timestamp_start": datetime.now().isoformat(),
        "files_scanned": len(file_map),
        "file_map": file_map
    }

    # Step 3: Per-file pass
    print("STEP 3: PER-FILE PASS")
    print("-" * 60)
    for i, file_info in enumerate(file_map, 1):
        print(f"[{i}/{len(file_map)}]", end=" ")
        process_file(file_info)
    print()

    # Update manifest
    manifest.update({
        "timestamp_end": datetime.now().isoformat(),
        "docs_created": docs_created,
        "bytes_written": total_bytes_written,
        "errors": errors
    })

    # Write manifest
    manifest_file = DOCS_DIR / "manifest.json"
    manifest_file.write_text(json.dumps(manifest, indent=2))
    print(f"✓ Manifest written: {manifest_file}")

    # Summary
    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Files scanned: {len(file_map)}")
    print(f"Docs created: {docs_created}")
    print(f"Bytes written: {total_bytes_written:,}")
    print(f"Errors: {len(errors)}")
    if errors:
        for error in errors[:5]:
            print(f"  - {error}")
        if len(errors) > 5:
            print(f"  ... and {len(errors) - 5} more")
    print()

if __name__ == '__main__':
    main()

```

## High-Level Overview

!/usr/bin/env python3

**Language:** Python

## Detailed Walkthrough

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

- ⚠️ Contains `unsafe` code blocks - requires careful review
- ⚠️ Uses `.unwrap()` - may panic on errors
- 🔒 Handles sensitive data - ensure proper security measures
- 📝 Contains TODO/FIXME comments - incomplete implementation

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

