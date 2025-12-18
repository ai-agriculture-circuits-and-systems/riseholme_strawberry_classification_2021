#!/usr/bin/env python3
"""
Create standard dataset split files from original split files.

The original splits are organized by scenario (R, U, RU, RUO) and split number (1, 2, 3).
We'll create standard split files for the most common scenario (RUO - all healthy categories).
"""

import os
from pathlib import Path
from collections import defaultdict


def parse_original_split_file(split_file_path):
    """Parse original split file and extract image names by category."""
    
    images_by_category = defaultdict(list)
    
    with open(split_file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            # Format: "Ripe/xxx.png" or "Unripe/xxx.png" etc.
            parts = line.split('/')
            if len(parts) == 2:
                category = parts[0].lower()  # Ripe -> ripe
                filename = parts[1]  # xxx.png
                stem = Path(filename).stem  # xxx (without extension)
                images_by_category[category].append(stem)
    
    return images_by_category


def create_standard_splits(root_dir, split_number=1, scenario='RUO'):
    """Create standard split files from original split files."""
    
    root_path = Path(root_dir)
    original_splits_dir = root_path / "data" / "origin" / "Riseholme-2021" / "Splits" / f"Split{split_number}"
    
    # Target directories for each subcategory
    subcategories = ['ripe', 'unripe', 'occluded', 'anomalous']
    target_sets_dirs = [root_path / "strawberries" / subcat / "sets" for subcat in subcategories]
    
    # Create target directories
    for target_sets_dir in target_sets_dirs:
        target_sets_dir.mkdir(parents=True, exist_ok=True)
    
    # Map scenario codes to file names
    scenario_map = {
        'R': 'R',
        'U': 'U',
        'RU': 'RU',
        'RUO': 'RUO'
    }
    
    scenario_code = scenario_map.get(scenario, 'RUO')
    
    # Read original split files
    train_file = original_splits_dir / f"Split{split_number}-{scenario_code}-Train.txt"
    val_file = original_splits_dir / f"Split{split_number}-{scenario_code}-Val.txt"
    test_file = original_splits_dir / f"Split{split_number}-{scenario_code}-Test.txt"
    
    all_images = set()
    
    # Process train split
    train_images = set()
    if train_file.exists():
        train_data = parse_original_split_file(train_file)
        for category, images in train_data.items():
            train_images.update(images)
            all_images.update(images)
        print(f"Train: {len(train_images)} images")
    else:
        print(f"Warning: Train file not found: {train_file}")
    
    # Process validation split
    val_images = set()
    if val_file.exists():
        val_data = parse_original_split_file(val_file)
        for category, images in val_data.items():
            val_images.update(images)
            all_images.update(images)
        print(f"Val: {len(val_images)} images")
    else:
        print(f"Warning: Val file not found: {val_file}")
    
    # Process test split
    test_images = set()
    if test_file.exists():
        test_data = parse_original_split_file(test_file)
        for category, images in test_data.items():
            test_images.update(images)
            all_images.update(images)
        print(f"Test: {len(test_images)} images")
    else:
        print(f"Warning: Test file not found: {test_file}")
    
    # Verify no overlap
    assert train_images.isdisjoint(val_images), "Train and Val overlap!"
    assert train_images.isdisjoint(test_images), "Train and Test overlap!"
    assert val_images.isdisjoint(test_images), "Val and Test overlap!"
    
    # Write standard split files
    def write_split_file(filepath, image_set):
        with open(filepath, 'w', encoding='utf-8') as f:
            for img_name in sorted(image_set):
                f.write(f"{img_name}\n")
    
    # Write split files to each subcategory's sets directory
    train_val_images = train_images | val_images
    
    for target_sets_dir in target_sets_dirs:
        write_split_file(target_sets_dir / "train.txt", train_images)
        write_split_file(target_sets_dir / "val.txt", val_images)
        write_split_file(target_sets_dir / "test.txt", test_images)
        write_split_file(target_sets_dir / "all.txt", all_images)
        write_split_file(target_sets_dir / "train_val.txt", train_val_images)
    
    print(f"\nSplit files created in subcategory sets directories")
    print(f"Total images: {len(all_images)}")
    print(f"Train: {len(train_images)}, Val: {len(val_images)}, Test: {len(test_images)}")
    print(f"Train+Val: {len(train_val_images)}")


def main():
    """Main function."""
    import sys
    
    if len(sys.argv) > 1:
        root_dir = sys.argv[1]
    else:
        root_dir = Path(__file__).parent.parent
    
    # Use Split1 with RUO scenario (all healthy categories) as default
    print("Creating standard split files from Split1-RUO...")
    create_standard_splits(root_dir, split_number=1, scenario='RUO')


if __name__ == "__main__":
    main()

