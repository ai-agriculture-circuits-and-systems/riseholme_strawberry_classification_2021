# Riseholme Strawberry Classification 2021 Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green?logo=creativecommons&logoColor=white)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-1.0.0-blue?logo=semver&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021)
[![GitHub stars](https://img.shields.io/github/stars/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021?style=flat&logo=github&label=Stars&color=orange&labelColor=orange&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021)
[![GitHub forks](https://img.shields.io/github/forks/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021?style=flat&logo=github&label=Forks&color=yellow&labelColor=yellow&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021)
[![GitHub watchers](https://img.shields.io/github/watchers/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021?style=flat&logo=github&label=Watchers&color=cyan&labelColor=cyan&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021)
[![GitHub issues](https://img.shields.io/github/issues/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021?style=flat&logo=github&label=Issues&color=red&labelColor=red&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021/issues)
[![GitHub pull requests](https://img.shields.io/github/issues-pr/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021?style=flat&logo=github&label=PRs&color=lime&labelColor=lime&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021/pulls)
[![GitHub contributors](https://img.shields.io/github/contributors/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021?style=flat&logo=github&label=Contributors&color=purple&labelColor=purple&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021/graphs/contributors)
[![GitHub last commit](https://img.shields.io/github/last-commit/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021?style=flat&logo=github&label=Last%20Commit&color=gray&labelColor=gray&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021/commits)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.xxxxx-indigo?logo=doi&logoColor=white)](https://doi.org/10.5281/zenodo.xxxxx)

A comprehensive dataset containing over 3,500 high-resolution images of strawberries at various growth stages, along with anomalous instances. This dataset is specifically designed for fruit anomaly detection research and robotic monitoring applications in agriculture.

- **Project page**: `https://github.com/ctyeong/Riseholme-2021`
- **Original paper**: `https://arxiv.org/abs/2109.10135`
- **Dataset repository**: `https://github.com/ai-agriculture-circuits-and-systems/riseholme_strawberry_classification_2021`

## TL;DR

- **Task**: Classification (Anomaly Detection)
- **Modality**: RGB
- **Platform**: Ground
- **Real/Synthetic**: Real
- **Images**: 3,520 labeled images
- **Classes**: 4 categories
  - **Ripe**: 462 images
  - **Unripe**: 2,406 images
  - **Occluded**: 499 images
  - **Anomalous**: 153 images
- **Resolution**: Variable (typically 59×61 to 75×81 pixels)
- **Annotations**: COCO JSON (image-level via full-image boxes)
- **Total annotations**: 3,520 (one per image for classification)
- **License**: CC BY 4.0 (see LICENSE)
- **Citation**: See below

## Table of Contents

- [Download](#download)
- [Dataset Structure](#dataset-structure)
- [Sample Images](#sample-images)
- [Annotation Schema](#annotation-schema)
- [Stats and Splits](#stats-and-splits)
- [Quick Start](#quick-start)
- [Evaluation and Baselines](#evaluation-and-baselines)
- [Datasheet (Data Card)](#datasheet-data-card)
- [Known Issues and Caveats](#known-issues-and-caveats)
- [License](#license)
- [Citation](#citation)
- [Changelog](#changelog)
- [Contact](#contact)

## Download

- **Original dataset**: `https://github.com/ctyeong/Riseholme-2021`
- **This repository**: Hosts structure and conversion scripts only; place the downloaded folders under this directory.
- **Local license file**: See `LICENSE` (CC BY 4.0).

## Dataset Structure

```
riseholme_strawberry_classification_2021/
├── strawberries/                          # Main category directory
│   ├── ripe/                              # Ripe subcategory
│   │   ├── csv/                           # CSV annotation files (per-image)
│   │   ├── json/                          # JSON annotation files (per-image, optional)
│   │   ├── images/                        # Image files
│   │   └── sets/                          # Dataset split files
│   │       ├── train.txt                  # Training set image list
│   │       ├── val.txt                    # Validation set image list
│   │       ├── test.txt                   # Test set image list
│   │       ├── all.txt                    # All images list
│   │       └── train_val.txt             # Train+val images list
│   ├── unripe/                            # Unripe subcategory
│   │   └── ...                           # Same structure as ripe
│   ├── occluded/                          # Occluded subcategory
│   │   └── ...                           # Same structure as ripe
│   ├── anomalous/                         # Anomalous subcategory
│   │   └── ...                           # Same structure as ripe
│   └── labelmap.json                     # Label mapping file
│
├── annotations/                           # COCO format JSON files (generated)
│   ├── ripe_instances_train.json
│   ├── ripe_instances_val.json
│   ├── ripe_instances_test.json
│   ├── unripe_instances_*.json
│   ├── occluded_instances_*.json
│   ├── anomalous_instances_*.json
│   └── combined_instances_*.json          # Combined multi-category files
│
├── scripts/                               # Utility scripts
│   ├── reorganize_dataset.py              # Reorganize dataset to standard structure
│   ├── create_csv_annotations.py          # Create CSV annotation files
│   ├── create_splits.py                   # Create dataset split files
│   ├── convert_to_coco.py                 # Convert CSV to COCO format
│   └── generate_annotations.py            # Generate JSON annotations (original script)
│
├── data/                                  # Data directory
│   └── origin/                            # Original data (preserved)
│       └── Riseholme-2021/               # Original dataset directory
│           ├── Data/                      # Original data structure
│           ├── Splits/                    # Original split files
│           └── README.md                  # Original documentation
│
├── LICENSE                                # License file
├── README.md                              # This file
└── requirements.txt                       # Python dependencies
```

**Splits**: Splits provided via `strawberries/{subcategory}/sets/*.txt`. List image basenames (no extension). If missing, all images are used. The same split files are used across all subcategories.

## Sample Images

<table>
  <tr>
    <th>Category</th>
    <th>Sample</th>
  </tr>
  <tr>
    <td><strong>Ripe</strong></td>
    <td>
      <img src="strawberries/ripe/images/977.png" alt="Ripe strawberry" width="260"/>
      <div align="center"><code>strawberries/ripe/images/977.png</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Unripe</strong></td>
    <td>
      <img src="strawberries/unripe/images/16.png" alt="Unripe strawberry" width="260"/>
      <div align="center"><code>strawberries/unripe/images/16.png</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Occluded</strong></td>
    <td>
      <img src="strawberries/occluded/images/123.png" alt="Occluded strawberry" width="260"/>
      <div align="center"><code>strawberries/occluded/images/123.png</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Anomalous</strong></td>
    <td>
      <img src="strawberries/anomalous/images/36.png" alt="Anomalous strawberry" width="260"/>
      <div align="center"><code>strawberries/anomalous/images/36.png</code></div>
    </td>
  </tr>
</table>

## Annotation Schema

- **CSV format** (stored under `strawberries/{subcategory}/csv/{image_name}.csv`):
  - Format: `#item,x,y,width,height,label`
  - Coordinates use the top-left corner as origin (0, 0)
  - Units are in pixels
  - Bounding box format: `[x, y, width, height]`
  - Label: Category ID (1=ripe, 2=unripe, 3=occluded, 4=anomalous)
  - For classification tasks, the bounding box typically covers the entire image `[0, 0, image_width, image_height]`

- **COCO format** (generated):
  - Generated using the provided conversion script
  - Follows standard COCO annotation format with images, annotations, and categories
  - Bounding boxes in `[x, y, width, height]` format

- **Label maps**: Label mapping defined in `strawberries/labelmap.json` (background, ripe, unripe, occluded, anomalous)

## Stats and Splits

### Dataset Statistics

| Category | Count | Percentage | Average Size (W×H) | Standard Deviation (W×H) |
|----------|-------|------------|-------------------|--------------------------|
| **Ripe** | 462 | 13.1% | 75×81 | 18×22 |
| **Unripe** | 2,406 | 68.4% | 59×61 | 17×22 |
| **Occluded** | 499 | 14.2% | 71×75 | 16×21 |
| **Anomalous** | 153 | 4.3% | 60×60 | 16×17 |
| **Total** | **3,520** | **100%** | **63×66** | **18×23** |

The severe class imbalance between normal and anomalous samples (95.7% vs 4.3%) simulates the rare occurrence of anomalous observations in realistic detection tasks.

### Data Splits

Splits provided via `strawberries/{subcategory}/sets/*.txt`. You may define your own splits by editing those files. The same split files are used across all subcategories.

The default splits are based on Split1-RUO scenario (all healthy categories: Ripe, Unripe, Occluded):
- **Train**: 2,356 images (70%)
- **Validation**: 337 images (10%)
- **Test**: 674 images (20%)

Note: The anomalous category is not included in the default splits as this dataset is designed for one-class classification (anomaly detection) tasks, where only normal samples are used during training.

## Quick Start

### Using COCO API

```python
from pycocotools.coco import COCO
import json

# Load COCO annotations
coco = COCO('annotations/ripe_instances_train.json')

# Get all image IDs
img_ids = coco.getImgIds()
print(f"Total images: {len(img_ids)}")

# Get all category IDs
cat_ids = coco.getCatIds()
categories = [coco.loadCats([id])[0]['name'] for id in cat_ids]
print(f"Categories: {categories}")

# Load a specific image and its annotations
img_id = img_ids[0]
img_info = coco.loadImgs([img_id])[0]
ann_ids = coco.getAnnIds(imgIds=[img_id])
anns = coco.loadAnns(ann_ids)

print(f"Image: {img_info['file_name']}")
print(f"Size: {img_info['width']}x{img_info['height']}")
print(f"Annotations: {len(anns)}")
```

### Converting to COCO format

If you need to regenerate COCO annotations from CSV files:

```bash
python scripts/convert_to_coco.py --root . --out annotations --combined
```

This will generate COCO format JSON files for each subcategory and combined files.

### Dependencies

**Required**:
- `Pillow>=9.5` (for image processing)

**Optional**:
- `pycocotools>=2.0.7` (for COCO API)

Install with:
```bash
pip install -r requirements.txt
```

## Evaluation and Baselines

- **Primary metric**: 
  - Classification: Accuracy, Precision, Recall, F1-score (per class and macro-averaged)
  - Anomaly Detection: AUROC (Area Under ROC Curve), AUPRC (Area Under Precision-Recall Curve)
- **Baseline results**: See original papers for baseline results
- **Note**: One-class classification is the primary target task, designed under the assumption that during training, only images of normal classes are available. We recommend learning models on "all" but the "anomalous" category to later detect anomalous images.

## Datasheet (Data Card)

### Motivation

This dataset was created to support research in fruit anomaly detection and robotic monitoring applications in agriculture. The dataset addresses the challenge of detecting anomalous strawberries in realistic agricultural settings.

### Composition

The dataset consists of:
- **Image types**: PNG images of strawberries captured using a side-mounted RGB camera on a Thorvald mobile robotic platform
- **Categories**: 4 classes (ripe, unripe, occluded, anomalous)
- **Annotation format**: Per-image CSV files with full-image bounding boxes for classification

### Collection Process

- **Source**: Images collected using a commercial mobile robotic platform (Thorvald) at the strawberry research farm at the Riseholme campus of the University of Lincoln, UK
- **Annotation tool**: Human experts examined each image to crop strawberry-centered regions and label them with one of the four categories
- **Validation**: Images verified for correct category labels

### Preprocessing

- Images stored as PNG files with variable resolution (typically 59×61 to 75×81 pixels)
- Data annotation involved human experts who examined each image to crop strawberry-centered regions
- Annotations provided in CSV format and converted to COCO format using the provided conversion script

### Distribution

- Dataset is distributed under CC BY 4.0 license
- Original source: `https://github.com/ctyeong/Riseholme-2021`

### Maintenance

- Dataset structure has been standardized according to the dataset structure specification
- COCO format annotations are generated from CSV files using the provided conversion script

## Known Issues and Caveats

1. **Class Imbalance**: The dataset has severe class imbalance (95.7% normal vs 4.3% anomalous), which reflects realistic scenarios but may require special handling during training.
2. **Small Image Resolution**: Images have variable resolution (typically 59×61 to 75×81 pixels), which is relatively small compared to typical computer vision datasets.
3. **Split Scenarios**: The original dataset provides multiple split scenarios (R, U, RU, RUO). The default splits in this standardized version use the RUO scenario (all healthy categories). Other scenarios can be created by modifying the split files.
4. **Anomalous Category**: The anomalous category is not included in the default train/val/test splits, as this dataset is designed for one-class classification tasks.
5. **Coordinate System**: All bounding boxes use the standard image coordinate system with origin at top-left corner (0, 0).

## License

This dataset is licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0).

Check the original dataset terms and cite appropriately.

See `LICENSE` file for full license text.

## Citation

If you use this dataset in your research, please cite one of the following papers:

```bibtex
@inproceedings{CWSC21,
  title={Self-supervised Representation Learning for Reliable Robotic Monitoring of Fruit Anomalies},
  author={Choi, Taeyeong and Would, Owen and Salazar-Gomez, Adrian and Cielniak, Grzegorz},
  booktitle={2022 International Conference on Robotics and Automation (ICRA)},
  pages={2266--2272},
  year={2022},
  organization={IEEE}
}
```

```bibtex
@article{CWSLC24,
  title={Channel randomisation: Self-supervised representation learning for reliable visual anomaly detection in speciality crops},
  author={Choi, Taeyeong and Would, Owen and Salazar-Gomez, Adrian and Liu, Xin and Cielniak, Grzegorz},
  journal={Computers and Electronics in Agriculture},
  volume={226},
  pages={109416},
  year={2024},
  publisher={Elsevier}
}
```

## Changelog

- **V1.0.0** (2025): Initial standardized structure and COCO conversion utility

## Contact

- **Maintainers**: Open to contributions via issue tracker
- **Original authors**: Taeyeong Choi (tchoi3@kennesaw.edu), Grzegorz Cielniak (gcielniak@lincoln.ac.uk)
- **Source**: `https://github.com/ctyeong/Riseholme-2021`

