#!/usr/bin/env python3
"""
Migrates legacy context.md files across all projects in ~/Projects/ to canonical AGENTS.md.
Removes legacy context.md symlinks so AGENTS.md is the single source of truth.
"""

import os
from pathlib import Path

PROJECTS_DIR = Path.home() / "Projects"

def migrate():
    print(f"Scanning {PROJECTS_DIR} for context.md files...")
    migrated = 0
    skipped = 0

    for root, dirs, files in os.walk(PROJECTS_DIR):
        # Ignore hidden folders (.git, .gemini, etc.)
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        
        current_dir = Path(root)
        context_file = current_dir / "context.md"
        agents_file = current_dir / "AGENTS.md"

        if context_file.exists() or context_file.is_symlink():
            # If AGENTS.md already exists and is not a symlink, remove legacy context.md symlink or back up file
            if agents_file.exists() and not agents_file.is_symlink():
                if context_file.is_symlink():
                    print(f"  [CLEANING SYMLINK] {current_dir.relative_to(PROJECTS_DIR)}: removing legacy context.md symlink")
                    context_file.unlink()
                    migrated += 1
                else:
                    print(f"  [NOTICE] Both exist in {current_dir.relative_to(PROJECTS_DIR)}. Backing up context.md -> context.md.bak")
                    context_file.rename(current_dir / "context.md.bak")
                    migrated += 1
                continue

            # Standard migration: rename context.md -> AGENTS.md
            print(f"  [MIGRATING] {current_dir.relative_to(PROJECTS_DIR)}: context.md -> AGENTS.md")
            context_file.rename(agents_file)
            migrated += 1
        elif agents_file.exists():
            skipped += 1

    print(f"\nMigration complete: {migrated} directories migrated, {skipped} already compliant.")

if __name__ == "__main__":
    migrate()
