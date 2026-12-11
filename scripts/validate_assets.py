"""
validate_assets.py
==================
Validates that all SVG assets exist and are properly formatted.
Checks README image paths against actual files.

Run: python scripts/validate_assets.py
"""

import os
import re
import xml.etree.ElementTree as ET

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
PROFILE_DIR = os.path.join(BASE_DIR, "profile")
README_PATH = os.path.join(BASE_DIR, "README.md")

# Expected SVG files
EXPECTED_ASSETS = [
    "hero.svg",
    "terminal.svg",
    "contribution.svg",
]

EXPECTED_PROFILE = [
    "about.svg",
    "skills.svg",
    "research.svg",
    "achievements.svg",
    "social.svg",
    "footer.svg",
    "project-1.svg",
    "project-2.svg",
    "project-3.svg",
    "project-4.svg",
]


def validate_svg(filepath):
    """Validate that a file is a well-formed SVG"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        # Check basic SVG structure
        if not content.strip().startswith('<svg'):
            return False, "Does not start with <svg tag"
        if '</svg>' not in content:
            return False, "Missing closing </svg> tag"
        # Try to parse as XML
        ET.fromstring(content)
        return True, "Valid SVG"
    except ET.ParseError as e:
        return False, f"XML parsing error: {e}"
    except Exception as e:
        return False, f"Error: {e}"


def validate_readme_links():
    """Check that image links in README correspond to existing files"""
    if not os.path.exists(README_PATH):
        print(f"  [ERROR] README.md not found at {README_PATH}")
        return False

    with open(README_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extract image paths from markdown
    # Pattern: ![alt](path) or <img src="path" />
    img_pattern = r'!\[.*?\]\((.*?)\)|<img[^>]+src="([^"]+)"'
    matches = re.findall(img_pattern, content)

    all_paths = []
    for match in matches:
        # match is a tuple (markdown_path, html_path)
        all_paths.extend([p for p in match if p])

    errors = []
    for path in all_paths:
        # Skip external URLs
        if path.startswith('http://') or path.startswith('https://'):
            continue

        # Resolve relative path
        full_path = os.path.join(BASE_DIR, path.replace('./', ''))
        if not os.path.exists(full_path):
            errors.append(f"  [ERROR] Image not found: {path}")
        else:
            print(f"  [OK] {path}")

    if errors:
        for error in errors:
            print(error)
        return False

    return True


def main():
    print("Validating SVG assets...")
    print()

    all_valid = True

    # Validate assets directory
    print("Checking assets directory:")
    for filename in EXPECTED_ASSETS:
        filepath = os.path.join(ASSETS_DIR, filename)
        if not os.path.exists(filepath):
            print(f"  [ERROR] {filename} not found")
            all_valid = False
        else:
            valid, msg = validate_svg(filepath)
            if valid:
                print(f"  [OK] {filename}")
            else:
                print(f"  [ERROR] {filename}: {msg}")
                all_valid = False

    print()

    # Validate profile directory
    print("Checking profile directory:")
    for filename in EXPECTED_PROFILE:
        filepath = os.path.join(PROFILE_DIR, filename)
        if not os.path.exists(filepath):
            print(f"  [ERROR] {filename} not found")
            all_valid = False
        else:
            valid, msg = validate_svg(filepath)
            if valid:
                print(f"  [OK] {filename}")
            else:
                print(f"  [ERROR] {filename}: {msg}")
                all_valid = False

    print()

    # Validate README links
    print("Checking README image links:")
    if validate_readme_links():
        print("  [OK] All image links valid")
    else:
        print("  [ERROR] Some image links are broken")
        all_valid = False

    print()
    if all_valid:
        print("[SUCCESS] All validations passed!")
    else:
        print("[FAILURE] Some validations failed!")

    return all_valid


if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
