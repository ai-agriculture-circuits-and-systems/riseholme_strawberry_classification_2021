#!/usr/bin/env python3
"""
Reorganize Riseholme-2021 dataset to standard structure.

This script reorganizes the original dataset structure to match the standardized
dataset structure specification.
"""

import os
import shutil
from pathlib import Path


def reorganize_dataset(root_dir):
    """Reorganize dataset from original structure to standard structure."""
    
    root_path = Path(root_dir)
    original_data_dir = root_path / "data" / "origin" / "Riseholme-2021" / "Data"
    target_base = root_path / "strawberries"
    
    # Mapping from original structure to standard structure
    category_mapping = {
        "Normal/Ripe": "ripe",
        "Normal/Unripe": "unripe",
        "Normal/Occluded": "occluded",
        "Anomalous": "anomalous"
    }
    
    print("Starting dataset reorganization...")
    print(f"Source: {original_data_dir}")
    print(f"Target: {target_base}")
    
    total_images = 0
    copied_images = 0
    
    # Process each category
    for original_path, subcategory in category_mapping.items():
        source_dir = original_data_dir / original_path
        target_images_dir = target_base / subcategory / "images"
        
        if not source_dir.exists():
            print(f"Warning: Source directory not found: {source_dir}")
            continue
        
        # Create target directory
        target_images_dir.mkdir(parents=True, exist_ok=True)
        
        # Copy all PNG images
        png_files = list(source_dir.glob("*.png"))
        total_images += len(png_files)
        
        print(f"\nProcessing {subcategory}:")
        print(f"  Found {len(png_files)} PNG files")
        
        for png_file in png_files:
            try:
                target_file = target_images_dir / png_file.name
                if not target_file.exists():
                    shutil.copy2(png_file, target_file)
                    copied_images += 1
                else:
                    print(f"  Warning: File already exists: {target_file.name}")
            except Exception as e:
                print(f"  Error copying {png_file.name}: {e}")
        
        print(f"  Copied {len(png_files)} images to {target_images_dir}")
    
    print(f"\nReorganization complete!")
    print(f"Total images processed: {total_images}")
    print(f"Images copied: {copied_images}")
    
    # Verify structure
    print("\nVerifying structure...")
    for subcategory in ["ripe", "unripe", "occluded", "anomalous"]:
        images_dir = target_base / subcategory / "images"
        if images_dir.exists():
            image_count = len(list(images_dir.glob("*.png")))
            print(f"  {subcategory}: {image_count} images")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        root_dir = sys.argv[1]
    else:
        root_dir = Path(__file__).parent.parent
    
    reorganize_dataset(root_dir)

