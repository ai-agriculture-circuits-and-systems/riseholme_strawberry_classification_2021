# Riseholme Strawberry Classification 2021 Dataset 🍓

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/ctyeong/Riseholme-2021)

A comprehensive dataset containing over 3,500 high-resolution images of strawberries at various growth stages, along with anomalous instances. This dataset is specifically designed for fruit anomaly detection research and robotic monitoring applications in agriculture.

**Project page**: `https://github.com/ctyeong/Riseholme-2021`

## TL;DR

- **Task**: Classification, One-class Classification (Anomaly Detection)
- **Modality**: RGB
- **Platform**: Ground (Thorvald mobile robotic platform)
- **Real/Synthetic**: Real
- **Images**: 3,520 strawberry images across 4 categories (ripe, unripe, occluded, anomalous)
- **Resolution**: Variable (typically 59×61 to 75×81 pixels)
- **Annotations**: CSV (per-image), COCO JSON (generated)
- **License**: CC BY 4.0
- **Citation**: see below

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

**Original dataset**: `https://github.com/ctyeong/Riseholme-2021`

This repo hosts structure and conversion scripts only; place the downloaded folders under this directory.

**Local license file**: See `LICENSE` in the root directory.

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

### CSV Format

Each image has a corresponding CSV annotation file in `strawberries/{subcategory}/csv/{image_name}.csv`:

```csv
#item,x,y,width,height,label
0,0,0,75,81,1
```

- **Coordinates**: `x, y` - top-left corner of bounding box (pixels)
- **Dimensions**: `width, height` - bounding box dimensions (pixels)
- **Label**: Category ID (1=ripe, 2=unripe, 3=occluded, 4=anomalous)

For classification tasks, the bounding box typically covers the entire image `[0, 0, image_width, image_height]`.

### COCO Format

COCO format JSON files are generated in the `annotations/` directory. Example structure:

```json
{
  "info": {
    "year": 2025,
    "version": "1.0",
    "description": "Riseholme Strawberry Classification ripe train split",
    "url": "https://github.com/ctyeong/Riseholme-2021"
  },
  "images": [
    {
      "id": 1234567890,
      "file_name": "strawberries/ripe/images/977.png",
      "width": 75,
      "height": 81
    }
  ],
  "annotations": [
    {
      "id": 1,
      "image_id": 1234567890,
      "category_id": 1,
      "bbox": [0, 0, 75, 81],
      "area": 6075,
      "iscrowd": 0
    }
  ],
  "categories": [
    {
      "id": 0,
      "name": "background",
      "supercategory": "background"
    },
    {
      "id": 1,
      "name": "ripe",
      "supercategory": "strawberry"
    },
    {
      "id": 2,
      "name": "unripe",
      "supercategory": "strawberry"
    },
    {
      "id": 3,
      "name": "occluded",
      "supercategory": "strawberry"
    },
    {
      "id": 4,
      "name": "anomalous",
      "supercategory": "strawberry"
    }
  ],
  "licenses": []
}
```

### Label Maps

Label mapping is defined in `strawberries/labelmap.json`:

```json
[
  {
    "object_id": 0,
    "label_id": 0,
    "keyboard_shortcut": "0",
    "object_name": "background"
  },
  {
    "object_id": 1,
    "label_id": 1,
    "keyboard_shortcut": "1",
    "object_name": "ripe"
  },
  {
    "object_id": 2,
    "label_id": 2,
    "keyboard_shortcut": "2",
    "object_name": "unripe"
  },
  {
    "object_id": 3,
    "label_id": 3,
    "keyboard_shortcut": "3",
    "object_name": "occluded"
  },
  {
    "object_id": 4,
    "label_id": 4,
    "keyboard_shortcut": "4",
    "object_name": "anomalous"
  }
]
```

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

### Convert to COCO Format

```bash
python scripts/convert_to_coco.py --root . --out annotations --combined
```

This will generate COCO format JSON files for each subcategory and combined files.

### Load with COCO API

```python
from pycocotools.coco import COCO
import json

# Load COCO annotation file
coco = COCO('annotations/ripe_instances_train.json')

# Get all image IDs
img_ids = coco.getImgIds()
print(f"Number of images: {len(img_ids)}")

# Get annotations for an image
ann_ids = coco.getAnnIds(imgIds=img_ids[0])
anns = coco.loadAnns(ann_ids)
print(f"Annotations: {anns}")
```

### Dependencies

Required:
- `Pillow>=9.5`

Optional (for COCO API):
- `pycocotools>=2.0.7`

Install dependencies:
```bash
pip install -r requirements.txt
```

## Evaluation and Baselines

### Target Application

**One-class Classification** is the primary target task, designed under the assumption that during training, only images of normal classes are available. Once trained, detectors are expected to classify anomalous instances. We recommend learning models on "all" but the "anomalous" category to later detect anomalous images.

### Evaluation Metrics

Common evaluation metrics for anomaly detection tasks:
- **AUROC** (Area Under ROC Curve)
- **AUPRC** (Area Under Precision-Recall Curve)
- **F1 Score**
- **Accuracy**

## Datasheet (Data Card)

### Motivation

This dataset was created to support research in fruit anomaly detection and robotic monitoring applications in agriculture. The dataset addresses the challenge of detecting anomalous strawberries in realistic agricultural settings.

### Composition

The dataset consists of 3,520 PNG images of strawberries captured using a side-mounted RGB camera on a Thorvald mobile robotic platform. Images are categorized into 4 classes:
- **Ripe**: Fully matured strawberries ready for harvest
- **Unripe**: Immature strawberries still developing
- **Occluded**: Healthy strawberries that are overlaying one another or covered by green stems
- **Anomalous**: Strawberries with health issues or diseases

### Collection Process

The dataset was collected using a commercial mobile robotic platform (Thorvald) at the strawberry research farm at the Riseholme campus of the University of Lincoln, UK. A side-mounted RGB camera captured images of normal and anomalous strawberries while the robot moved along lanes in polytunnels.

### Preprocessing

Data annotation involved human experts who examined each image to crop strawberry-centered regions and label them with one of the four categories. Each image is stored as a PNG file with variable resolution (typically 59×61 to 75×81 pixels).

### Distribution

The dataset is distributed under the Creative Commons Attribution 4.0 International License (CC BY 4.0), allowing commercial use with attribution.

### Maintenance

The dataset is maintained by the original authors. For updates and issues, please refer to the original repository: `https://github.com/ctyeong/Riseholme-2021`

## Known Issues and Caveats

1. **Class Imbalance**: The dataset has severe class imbalance (95.7% normal vs 4.3% anomalous), which reflects realistic scenarios but may require special handling during training.

2. **Image Resolution**: Images have variable resolution (typically 59×61 to 75×81 pixels), which is relatively small compared to typical computer vision datasets.

3. **Split Scenarios**: The original dataset provides multiple split scenarios (R, U, RU, RUO). The default splits in this standardized version use the RUO scenario (all healthy categories). Other scenarios can be created by modifying the split files.

4. **Anomalous Category**: The anomalous category is not included in the default train/val/test splits, as this dataset is designed for one-class classification tasks.

5. **Coordinate System**: All bounding boxes use the standard image coordinate system with origin at top-left corner (0, 0).

## License

This dataset is licensed under the **Creative Commons Attribution 4.0 International License (CC BY 4.0)**.

See `LICENSE` file in the root directory for full license text.

**Summary**: You are free to:
- Share — copy and redistribute the material in any medium or format
- Adapt — remix, transform, and build upon the material for any purpose, even commercially

Under the following terms:
- Attribution — You must give appropriate credit, provide a link to the license, and indicate if changes were made.

Check the original dataset terms and cite appropriately.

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

**Maintainers**: 
- Dataset structure and conversion scripts maintained by the standardization team

**Original Authors**:
- **Taeyeong Choi**: tchoi3@kennesaw.edu
- **Grzegorz Cielniak**: gcielniak@lincoln.ac.uk

**Source**: 
- Repository: `https://github.com/ctyeong/Riseholme-2021`
- Paper 1: [arXiv:2109.10135](https://arxiv.org/abs/2109.10135)
- Paper 2: [Computers and Electronics in Agriculture](https://doi.org/10.1016/j.compag.2024.109416)

