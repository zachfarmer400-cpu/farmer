#!/usr/bin/env python3
"""
Desktop File Organizer
Sorts files in a directory by their file extensions into organized folders.
"""

import os
import shutil
from pathlib import Path
from collections import defaultdict

def sort_files_by_type(directory_path):
    """
    Sort files in the specified directory into folders based on file extensions.

    Args:
        directory_path: Path to the directory to organize
    """
    # Convert to Path object for easier manipulation
    directory = Path(directory_path)

    # Check if directory exists
    if not directory.exists():
        print(f"Error: Directory '{directory_path}' does not exist!")
        return

    if not directory.is_dir():
        print(f"Error: '{directory_path}' is not a directory!")
        return

    # Dictionary to track file movements
    file_count = defaultdict(int)

    # Get all files in the directory (not subdirectories)
    files = [f for f in directory.iterdir() if f.is_file()]

    if not files:
        print(f"No files found in '{directory_path}'")
        return

    print(f"Found {len(files)} files to organize...")
    print("-" * 50)

    # Process each file
    for file_path in files:
        # Get file extension (without the dot, lowercase)
        extension = file_path.suffix.lower().lstrip('.')

        # Skip files without extension
        if not extension:
            extension = "no_extension"

        # Create folder name based on extension
        folder_name = extension.upper()
        target_folder = directory / folder_name

        # Create the folder if it doesn't exist
        target_folder.mkdir(exist_ok=True)

        # Define target path
        target_path = target_folder / file_path.name

        # Handle file name conflicts
        if target_path.exists():
            # Add a number to the filename
            counter = 1
            stem = file_path.stem
            while target_path.exists():
                new_name = f"{stem}_{counter}{file_path.suffix}"
                target_path = target_folder / new_name
                counter += 1

        try:
            # Move the file
            shutil.move(str(file_path), str(target_path))
            file_count[folder_name] += 1
            print(f"✓ Moved: {file_path.name} → {folder_name}/")
        except Exception as e:
            print(f"✗ Error moving {file_path.name}: {e}")

    # Print summary
    print("-" * 50)
    print("\nOrganization Summary:")
    for folder, count in sorted(file_count.items()):
        print(f"  {folder}: {count} file(s)")
    print(f"\nTotal files organized: {sum(file_count.values())}")

def main():
    # Default path to Windows Desktop
    # You can change this path if needed
    desktop_path = r"C:\Users\zachf\OneDrive\Desktop"

    print("=" * 50)
    print("Desktop File Organizer")
    print("=" * 50)
    print(f"Target directory: {desktop_path}\n")

    # Ask for confirmation
    response = input("Do you want to organize files in this directory? (yes/no): ")

    if response.lower() in ['yes', 'y']:
        sort_files_by_type(desktop_path)
        print("\n✓ Organization complete!")
    else:
        print("Operation cancelled.")

if __name__ == "__main__":
    main()
