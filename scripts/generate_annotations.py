import os
import json
import random
import time
from pathlib import Path

def generate_unique_id():
    """Generate unique ID: 7 random digits + 3 digit timestamp"""
    random_part = random.randint(1000000, 9999999)
    timestamp_part = int(time.time()) % 1000
    return int(f"{random_part}{timestamp_part:03d}")

def get_image_size_from_folder(category):
    """Get image dimensions based on README statistics"""
    size_map = {
        "Ripe": (75, 81),
        "Unripe": (59, 61), 
        "Occluded": (71, 75),
        "Anomalous": (60, 60)
    }
    return size_map.get(category, (63, 66))

def create_annotation_data(image_path, category, base_path, unique_id):
    """Create annotation data for single image"""
    
    # Get file information
    file_name = Path(image_path).stem
    width, height = get_image_size_from_folder(category)
    file_size = os.path.getsize(image_path)
    
    # Get relative folder path
    relative_path = str(Path(image_path).relative_to(base_path))
    
    # Create annotation data
    annotation_data = {
        "info": {
            "description": f"Riseholme-2021 Strawberry Dataset - {category} Category",
            "version": "1.0",
            "year": 2025,
            "contributor": "search engine",
            "source": "augmented",
            "license": {
                "name": "Creative Commons Attribution 4.0 International",
                "url": "https://creativecommons.org/licenses/by/4.0/"
            }
        },
        "images": [
            {
                "id": unique_id,
                "width": width,
                "height": height,
                "file_name": f"{file_name}.png",
                "size": file_size,
                "format": "PNG",
                "url": "",
                "hash": "",
                "status": "success",
                "category": category.upper(),
                "folder_path": relative_path,
                "dataset_info": {
                    "total_images": 3520,
                    "category_count": get_category_count(category),
                    "category_percentage": get_category_percentage(category)
                }
            }
        ],
        "annotations": [
            {
                "id": unique_id,
                "image_id": unique_id,
                "category_id": 1,
                "bbox": [0, 0, width, height],
                "area": width * height,
                "iscrowd": 0,
                "strawberry_condition": category.lower(),
                "growth_stage": get_growth_stage(category),
                "data_collection": {
                    "platform": "Thorvald mobile robotic platform",
                    "location": "Riseholme campus, University of Lincoln, UK",
                    "environment": "Polytunnel strawberry research farm",
                    "camera": "Side-mounted RGB camera"
                }
            }
        ],
        "categories": [
            {
                "id": 1,
                "name": category.upper(),
                "supercategory": "STRAWBERRY",
                "description": get_category_description(category),
                "dataset_statistics": {
                    "count": get_category_count(category),
                    "percentage": get_category_percentage(category),
                    "average_size": get_image_size_from_folder(category)
                }
            }
        ]
    }
    
    return annotation_data

def get_growth_stage(category):
    """Get strawberry growth stage description"""
    stage_map = {
        "Ripe": "mature",
        "Unripe": "immature", 
        "Occluded": "partially_visible",
        "Anomalous": "diseased"
    }
    return stage_map.get(category, "unknown")

def get_category_description(category):
    """Get category description"""
    desc_map = {
        "Ripe": "Fully matured strawberry ready for harvest",
        "Unripe": "Immature strawberry still developing",
        "Occluded": "Strawberry partially covered by leaves or other strawberries",
        "Anomalous": "Strawberry with health issues or diseases"
    }
    return desc_map.get(category, "Strawberry image")

def get_category_count(category):
    """Get category count from README statistics"""
    count_map = {
        "Ripe": 462,
        "Unripe": 2406,
        "Occluded": 499,
        "Anomalous": 153
    }
    return count_map.get(category, 0)

def get_category_percentage(category):
    """Get category percentage from README statistics"""
    percentage_map = {
        "Ripe": "13.1%",
        "Unripe": "68.4%",
        "Occluded": "14.2%",
        "Anomalous": "4.3%"
    }
    return percentage_map.get(category, "0%")

def main():
    """Main function: generate annotation files for all images in their respective directories"""
    
    print("Starting annotation generation...")
    
    # Base path
    base_path = Path(__file__).parent.parent / "data/origin/Riseholme-2021/Data"
    print(f"Base path: {base_path}")
    
    # Category mapping based on folder structure
    category_mapping = {
        "Normal/Ripe": "Ripe",
        "Normal/Unripe": "Unripe", 
        "Normal/Occluded": "Occluded",
        "Anomalous": "Anomalous"
    }
    
    total_files = 0
    processed_files = 0
    used_ids = set()
    
    # Process all category directories
    for folder_path, category in category_mapping.items():
        full_path = base_path / folder_path
        
        if not full_path.exists():
            print(f"Directory not found: {full_path}")
            continue
            
        print(f"Processing category: {category}")
        
        # Get all PNG files in this directory
        png_files = list(full_path.glob("*.png"))
        total_files += len(png_files)
        print(f"Found {len(png_files)} PNG files in {category}")
        
        for png_file in png_files:
            try:
                # Generate unique ID ensuring uniqueness
                unique_id = generate_unique_id()
                while unique_id in used_ids:
                    unique_id = generate_unique_id()
                used_ids.add(unique_id)
                
                # Create annotation data
                annotation_data = create_annotation_data(png_file, category, base_path, unique_id)
                
                # Generate annotation filename (same as image filename but with .json extension)
                annotation_filename = f"{png_file.stem}.json"
                annotation_filepath = png_file.parent / annotation_filename
                
                # Save annotation file in the same directory as the image
                with open(annotation_filepath, 'w', encoding='utf-8') as f:
                    json.dump(annotation_data, f, indent=2, ensure_ascii=False)
                
                processed_files += 1
                
                if processed_files % 100 == 0:
                    print(f"Processed: {processed_files} files")
                    
            except Exception as e:
                print(f"Error processing file {png_file}: {e}")
    
    print(f"\nComplete! Processed {processed_files}/{total_files} files")
    print("Annotation files saved in the same directories as their corresponding images")
    
    # Show some statistics
    print("\nAnnotation Statistics:")
    for folder_path, category in category_mapping.items():
        full_path = base_path / folder_path
        if full_path.exists():
            png_files = list(full_path.glob("*.png"))
            json_files = list(full_path.glob("*.json"))
            print(f"{category}: {len(png_files)} PNG files, {len(json_files)} JSON files")

if __name__ == "__main__":
    main() 