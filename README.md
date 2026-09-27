# Vehicle Damage Assessment

A computer vision application that detects damaged vehicle components from vehicle images and estimates repair costs using YOLOv8 and Streamlit.

## Overview

The application takes a vehicle image as input and uses a trained YOLOv8 model to detect and localize damaged components. The detected components are mapped to predefined repair-cost estimates and displayed through a Streamlit interface.

## Demo

![Vehicle Damage Assessment Demo](screenshots/demo.png)

## Features

- Vehicle image upload
- YOLOv8-based damage detection
- Bounding-box localization
- Detection confidence scores
- Damaged component identification
- Estimated repair cost calculation

## Model

- YOLOv8 Medium (`yolov8m.pt`)
- 75 epochs
- Image size: 640 × 640
- Batch size: 16
- Dataset: Roboflow YOLO format

## Tech Stack

- Python
- YOLOv8
- Ultralytics
- Streamlit
- Pillow
- Pandas

## Project Flow

```text
Vehicle Image
      ↓
YOLOv8 Object Detection
      ↓
Damaged Component Detection
      ↓
Component Identification
      ↓
Repair Cost Estimation
      ↓
Streamlit Interface