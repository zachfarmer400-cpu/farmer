#!/usr/bin/env python3
"""
Desktop File Organizer - UNDO Script
Moves files back from organized folders to the main Desktop directory.
"""

import os
import shutil
from pathlib import Path
from collections import defaultdict

def undo_file_organization(directory_path):
    """
    Undo the file organization by moving files from subfolders back to the main directory.

    Args:
        directory_path: Path to the directory where files were organized
    """
    # Convert to Path object
    directory = Path(directory_path)

    # Check if directory exists
    if not directory.exists():
        print(f"Error: Directory '{directory_path}' does not exist!")
        return

    if not directory.is_dir():
        print(f"Error: '{directory_path}' is not a directory!")
        return

    # Track files moved
    file_count = 0
    folders_processed = []

    # Get all subdirectories
    subdirs = [d for d in directory.iterdir() if d.is_dir()]

    if not subdirs:
        print(f"No subdirectories found in '{directory_path}'")
        print("Nothing to undo!")
        return

    print(f"Found {len(subdirs)} folder(s) to process...")
    print("-" * 50)

    # Process each subdirectory
    for subdir in subdirs:
        # Get all files in this subdirectory
        files = [f for f in subdir.iterdir() if f.is_file()]

        if not files:
            continue

        folders_processed.append(subdir.name)
        print(f"\nProcessing folder: {subdir.name}/")

        for file_path in files:
            # Define target path (back to main directory)
            target_path = directory / file_path.name

            # Handle file name conflicts
            if target_path.exists():
                # Add a number to the filename
                counter = 1
                stem = file_path.stem
                suffix = file_path.suffix
                while target_path.exists():
                    new_name = f"{stem}_restored_{counter}{suffix}"
                    target_path = directory / new_name
                    counter += 1

            try:
                # Move the file back
                shutil.move(str(file_path), str(target_path))
                file_count += 1
                print(f"  ✓ Restored: {file_path.name}")
            except Exception as e:
                print(f"  ✗ Error restoring {file_path.name}: {e}")

    print("-" * 50)

    # Ask if user wants to delete empty folders
    if folders_processed:
        print(f"\n{file_count} file(s) restored successfully!")
        print(f"\nFolders processed: {', '.join(folders_processed)}")

        # Check which folders are now empty
        empty_folders = []
        for subdir in subdirs:
            if subdir.exists() and not any(subdir.iterdir()):
                empty_folders.append(subdir)

        if empty_folders:
            print(f"\nFound {len(empty_folders)} empty folder(s):")
            for folder in empty_folders:
                print(f"  - {folder.name}/")

            response = input("\nDo you want to delete these empty folders? (yes/no): ")
            if response.lower() in ['yes', 'y']:
                for folder in empty_folders:
                    try:
                        folder.rmdir()
                        print(f"  ✓ Deleted: {folder.name}/")
                    except Exception as e:
                        print(f"  ✗ Error deleting {folder.name}/: {e}")
    else:
        print("\nNo files were found to restore.")

def main():
    # Default path to Windows Desktop
    desktop_path = r"C:\Users\zachf\OneDrive\Desktop"

    print("=" * 50)
    print("Desktop File Organizer - UNDO")
    print("=" * 50)
    print(f"Target directory: {desktop_path}\n")
    print("This will move files from organized folders back to the Desktop.")

    # Ask for confirmation
    response = input("\nDo you want to undo the file organization? (yes/no): ")

    if response.lower() in ['yes', 'y']:
        undo_file_organization(desktop_path)
        print("\n✓ Undo operation complete!")
    else:
        print("Operation cancelled.")

if __name__ == "__main__":
    main()
