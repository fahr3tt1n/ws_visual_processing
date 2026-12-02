# TEKNOFEST Fighter UAV — Target Detection and Lock-on System

Developed in accordance with the **TEKNOFEST Fighter UAV** competition requirements, this project is a computer vision application that detects and tracks aerial vehicles (aircraft/UAVs) in real time from a video source and performs **target lock-on** based on specific engagement rules.

---

## Key Features

* **Real-Time Object Detection and Tracking:** Uses the Ultralytics **YOLO11n** model and its built-in object tracking algorithm (`model.track`) to assign a unique tracking ID (`Track ID`) to each target.
* **Path-Independent Execution:** Uses Python's `pathlib` (`BASE_DIR`) to resolve model weights and video paths relative to the script's directory, preventing working-directory errors regardless of where the script is launched from.
* **Class Filtering:** Filters strictly for the aerial vehicle class in the COCO dataset (`classes=[4]` - Airplane) to eliminate false positives from irrelevant objects.
* **Target Hit Zone (ROI) Verification:** Defines the region spanning **25% - 75%** horizontally and **10% - 90%** vertically on the screen as the yellow safe engagement/hit zone.
* **Target Size Ratio Validation:** Checks whether the target's width or height covers **at least 5%** of the screen resolution as a mandatory lock-on condition.
* **Dynamic Visual Feedback:**
  * **Red Bounding Box (`Locked`):** If the target's center point is inside the yellow hit zone and its size ratio is 5% or greater, the target is locked.
  * **Green Bounding Box (`outside/ too small`):** If the target is outside the hit zone or too small for a valid lock, tracking continues without engaging lock-on.

---

## Project Structure

```text
teknofest-fighter-uav-tracking/
├── main.py              # Main target tracking & lock-on script
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
├── .gitignore           # Git ignore rules
└── dogfight.mp4         # Input test video (not included in repo; see link below)
```

---

## Test Video (`dogfight.mp4`)

Due to GitHub file size limits, `dogfight.mp4` is hosted on Google Drive. Download it and place it in the project root directory before running `main.py`:

* **Download `dogfight.mp4`:** [Google Drive](https://drive.google.com/file/d/1ZQkdUcZsISD97XtEhunB8av5yFV5jVHw/view?usp=sharing)


