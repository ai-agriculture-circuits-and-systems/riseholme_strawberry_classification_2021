# Riseholme-2021 Dataset 🍓

## Overview
Riseholme-2021 is a comprehensive dataset containing over 3,500 high-resolution images of strawberries at various growth stages, along with anomalous instances. This dataset is specifically designed for fruit anomaly detection research and robotic monitoring applications in agriculture.

## Dataset Details
- **Format**: High-resolution PNG images
- **Total Images**: 3,520
- **Categories**: 4 (Ripe, Unripe, Occluded, Anomalous)
- **License**: Creative Commons Attribution 4.0 License
- **Target Task**: One-class Classification for anomaly detection

## Dataset Structure

The dataset is organized in a hierarchical directory structure as follows:

```
Riseholme-2021/
  Data/
    Normal/
      Ripe/
        img1.png
        img1.json
        ...
      Unripe/
        img2.png
        img2.json
        ...
      Occluded/
        img3.png
        img3.json
        ...
    Anomalous/
      img4.png
      img4.json
      ...
  Splits/
    Split1/
      Split1-R-Train.txt
      Split1-R-Val.txt
      Split1-R-Test.txt
      Split1-U-Train.txt
      Split1-U-Val.txt
      Split1-U-Test.txt
      Split1-RU-Train.txt
      Split1-RU-Val.txt
      Split1-RU-Test.txt
      Split1-RUO-Train.txt
      Split1-RUO-Val.txt
      Split1-RUO-Test.txt
    Split2/
      ...
    Split3/
      ...
```

- The first-level directory under `Data/` is the health status (Normal vs Anomalous)
- The second-level directory under `Normal/` is the growth stage (Ripe, Unripe, Occluded)
- Each image file is stored in its corresponding category folder
- For every image, a JSON file with the same name is generated in the same folder, containing the annotation and metadata

## Label Structure

Each image has a corresponding JSON annotation file with the following structure:

```json
{
  "info": {
    "description": "Riseholme-2021 Strawberry Dataset - [Category] Category",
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
      "id": 1234567890,
      "width": 75,
      "height": 81,
      "file_name": "img1.png",
      "size": 19444,
      "format": "PNG",
      "url": "",
      "hash": "",
      "status": "success",
      "category": "RIPE",
      "folder_path": "Normal/Ripe/img1.png",
      "dataset_info": {
        "total_images": 3520,
        "category_count": 462,
        "category_percentage": "13.1%"
      }
    }
  ],
  "annotations": [
    {
      "id": 1234567890,
      "image_id": 1234567890,
      "category_id": 1,
      "bbox": [0, 0, 75, 81],
      "area": 6075,
      "iscrowd": 0,
      "strawberry_condition": "ripe",
      "growth_stage": "mature",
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
      "name": "RIPE",
      "supercategory": "STRAWBERRY",
      "description": "Fully matured strawberry ready for harvest",
      "dataset_statistics": {
        "count": 462,
        "percentage": "13.1%",
        "average_size": [75, 81]
      }
    }
  ]
}
```

- `categories`: Contains the current image's type and its supercategory (STRAWBERRY)
- `category_id`: Uniquely identifies each category
- `annotations`: Contains bounding box information and additional metadata
- `images`: Contains comprehensive metadata for the image including dataset statistics

## Data Collection
The dataset was collected using a commercial mobile robotic platform (Thorvald) at the strawberry research farm at the Riseholme campus of the University of Lincoln, UK. A side-mounted RGB camera captured images of normal and anomalous strawberries while the robot moved along lanes in polytunnels.

## Data Annotation
Data annotation involved human experts who examined each image to crop strawberry-centered regions and label them with one of the following categories:
- **Ripe**: Fully matured strawberries ready for harvest
- **Unripe**: Immature strawberries still developing
- **Occluded**: Healthy strawberries that are overlaying one another or covered by green stems
- **Anomalous**: Strawberries with health issues or diseases

## Dataset Statistics

| Category | Count | Percentage | Average Size (W×H) | Standard Deviation (W×H) |
|----------|-------|------------|-------------------|--------------------------|
| **Ripe** | 462 | 13.1% | 75×81 | 18×22 |
| **Unripe** | 2,406 | 68.4% | 59×61 | 17×22 |
| **Occluded** | 499 | 14.2% | 71×75 | 16×21 |
| **Anomalous** | 153 | 4.3% | 60×60 | 16×17 |
| **Total** | **3,520** | **100%** | **63×66** | **18×23** |

The severe class imbalance between normal and anomalous samples (95.7% vs 4.3%) simulates the rare occurrence of anomalous observations in realistic detection tasks.

## Random Splits
The dataset is provided with three random splits for estimating the overall performance of learning-based detection algorithms. Each split has exclusive sets of 70%, 10%, and 20% "normal" samples for training, validation, and test, respectively. Four scenarios are considered:

1. **Ripe (R)**: Only ripe strawberries as normal class
2. **Unripe (U)**: Only unripe strawberries as normal class  
3. **Ripe + Unripe (RU)**: Both ripe and unripe strawberries as normal class
4. **Ripe + Unripe + Occluded (RUO)**: All healthy categories as normal class

## Target Application
**One-class Classification** is the primary target task, designed under the assumption that during training, only images of normal classes are available. Once trained, detectors are expected to classify anomalous instances. We recommend learning models on "all" but the "anomalous" category to later detect anomalous images.

## Citation
If you use this dataset in your research, please cite one of the following papers:

```
@inproceedings{CWSC21,
  title={Self-supervised Representation Learning for Reliable Robotic Monitoring of Fruit Anomalies},
  author={Choi, Taeyeong and Would, Owen and Salazar-Gomez, Adrian and Cielniak, Grzegorz},
  booktitle={2022 International Conference on Robotics and Automation (ICRA)},
  pages={2266--2272},
  year={2022},
  organization={IEEE}
}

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

## Usage
For detailed information about using this dataset, please refer to the original repository and papers. The dataset is designed to encourage more researchers to develop interests in fruit anomaly detection, which is one of the most promising tasks where AI/Robotic systems could help transform agriculture.

## Source
- **Repository**: [Riseholme-2021 GitHub](https://github.com/ctyeong/Riseholme-2021)
- **Paper 1**: [arXiv:2109.10135](https://arxiv.org/abs/2109.10135)
- **Paper 2**: [Computers and Electronics in Agriculture](https://doi.org/10.1016/j.compag.2024.109416)

## License
This dataset is licensed under the Creative Commons Attribution 4.0 International License. See the license details in the citation section.

## Contact
If you have any questions about the dataset, please contact:
- **Taeyeong Choi**: tchoi3@kennesaw.edu
- **Grzegorz Cielniak**: gcielniak@lincoln.ac.uk
