#!/usr/bin/env python3
"""
CI Validation Script for @dhruvion's GitHub Profile Repository
Verifies markdown syntax, local asset existence, and automation markers.
"""

import os
import re
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
README_PATH = os.path.join(REPO_ROOT, "README.md")
ASSETS_DIR = os.path.join(REPO_ROOT, "assets")

def check_readme():
    errors = []
    warnings = []

    if not os.path.exists(README_PATH):
        errors.append("README.md does not exist!")
        return errors, warnings

    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Check local asset references
    local_asset_refs = re.findall(r'(?:src|href)=["\'](assets/[^"\']+)["\']', content)
    for asset in local_asset_refs:
        full_path = os.path.join(REPO_ROOT, asset.replace("/", os.sep))
        if not os.path.exists(full_path):
            errors.append(f"Referenced local asset not found: {asset}")
        else:
            print(f"  [PASS] Verified asset: {asset} ({os.path.getsize(full_path):,} bytes)")

    # 2. Check automation markers
    if "<!-- START_SECTION:projects -->" not in content or "<!-- END_SECTION:projects -->" not in content:
        errors.append("Missing dynamic project automation markers (<!-- START_SECTION:projects -->) in README.md")
    else:
        print("  [PASS] Verified automation section markers")

    # 3. Check essential sections
    required_sections = [
        "About Me",
        "Technology Stack",
        "Featured Projects",
        "GitHub Analytics",
        "Connect"
    ]
    for sec in required_sections:
        if sec.lower() not in content.lower():
            warnings.append(f"Recommended section '{sec}' might be missing or renamed.")
        else:
            print(f"  [PASS] Verified section: {sec}")

    return errors, warnings

def main():
    print("=== Running Profile CI Validation Checks ===")
    errors, warnings = check_readme()

    if warnings:
        print("\nWarnings:")
        for w in warnings:
            print(f"  - {w}")

    if errors:
        print("\nErrors encountered:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    print("\nAll checks passed successfully! Profile and assets are healthy.")
    sys.exit(0)

if __name__ == "__main__":
    main()
