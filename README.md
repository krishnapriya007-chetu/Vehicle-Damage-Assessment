# Vehicle Damage Assessment

A computer vision application that detects damaged vehicle components from vehicle images and estimates repair costs using YOLOv8 and Streamlit.

## Features

- Detects damaged vehicle components using YOLOv8
- Localizes damage with bounding boxes
- Displays detection confidence
- Estimates repair cost for detected components
- Streamlit-based interface for image upload and inference

## Model

- YOLOv8 Medium (`yolov8m.pt`)
- 75 training epochs
- Image size: 640 × 640
- Batch size: 16
- Dataset: Roboflow YOLO format

## Tech Stack

Python, YOLOv8, Ultralytics, Streamlit, Pillow, Pandas

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py

Upload a vehicle image to view the detected damaged components and estimated repair cost.

Project Flow
Vehicle Image → YOLOv8 → Damage Detection → Component Identification → Cost Estimation
Note

Repair costs are predefined estimates for demonstration purposes and should not be considered actual insurance or workshop quotations.


After replacing your current README, run:

```powershell
git add README.md
git commit -m "Update README"
git push