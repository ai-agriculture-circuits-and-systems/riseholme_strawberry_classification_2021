#!/usr/bin/env python3
"""
Create CSV annotation files for classification task.

For classification tasks, each image gets a CSV file with a full-image bounding box.
The label corresponds to the subcategory ID from labelmap.json.
"""

import csv
from pathlib import Path
from PIL import Image


def get_image_size(image_path):
    """Get image dimensions."""
    try:
        with Image.open(image_path) as img:
            return img.size  # Returns (width, height)
    except Exception as e:
        print(f"Error reading image {image_path}: {e}")
        return None


def create_csv_annotation(image_path, csv_path, category_id):
    """Create CSV annotation file for a single image."""
    
    # Get image dimensions
    size = get_image_size(image_path)
    if size is None:
        return False
    
    width, height = size
    
    # Create CSV file with full-image bounding box
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['#item', 'x', 'y', 'width', 'height', 'label'])
        writer.writerow([0, 0, 0, width, height, category_id])
    
    return True


def create_csv_annotations_for_category(root_dir, subcategory):
    """Create CSV annotations for all images in a subcategory."""
    
    root_path = Path(root_dir)
    images_dir = root_path / "strawberries" / subcategory / "images"
    csv_dir = root_path / "strawberries" / subcategory / "csv"
    
    # Create CSV directory if it doesn't exist
    csv_dir.mkdir(parents=True, exist_ok=True)
    
    # Category ID mapping (from labelmap.json)
    category_id_map = {
        "ripe": 1,
        "unripe": 2,
        "occluded": 3,
        "anomalous": 4
    }
    
    category_id = category_id_map.get(subcategory, 0)
    
    # Get all PNG images
    png_files = list(images_dir.glob("*.png"))
    
    print(f"\nProcessing {subcategory}:")
    print(f"  Found {len(png_files)} PNG files")
    
    created_count = 0
    skipped_count = 0
    
    for png_file in png_files:
        csv_file = csv_dir / f"{png_file.stem}.csv"
        
        # Skip if CSV already exists
        if csv_file.exists():
            skipped_count += 1
            continue
        
        if create_csv_annotation(png_file, csv_file, category_id):
            created_count += 1
        else:
            print(f"  Error creating CSV for {png_file.name}")
    
    print(f"  Created {created_count} CSV files")
    if skipped_count > 0:
        print(f"  Skipped {skipped_count} existing CSV files")
    
    return created_count


def main():
    """Main function to create CSV annotations for all subcategories."""
    
    import sys
    
    if len(sys.argv) > 1:
        root_dir = sys.argv[1]
    else:
        root_dir = Path(__file__).parent.parent
    
    root_path = Path(root_dir)
    
    print("Creating CSV annotation files...")
    print(f"Root directory: {root_path}")
    
    subcategories = ["ripe", "unripe", "occluded", "anomalous"]
    total_created = 0
    
    for subcategory in subcategories:
        created = create_csv_annotations_for_category(root_path, subcategory)
        total_created += created
    
    print(f"\nTotal CSV files created: {total_created}")


if __name__ == "__main__":
    main()





