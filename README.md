<div align="center">

# 🩸 Blood-Cell-Counter — YOLOv8 Microscopy Detection & Differential Counting

**Automated Detection and Counting of Red Blood Cells (RBC), White Blood Cells (WBC), and Platelets from Peripheral Blood Smears**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![YOLOv8](https://img.shields.io/badge/Ultralytics-YOLOv8-00FFFF?style=for-the-badge)](https://docs.ultralytics.com)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)


<br>

![YOLOv8 Blood Cell Detection Preview](docs/detection_preview.png)

</div>

---

## 🎯 Overview

**Blood-Cell-Counter** detects and counts three hematology cell classes (`WBC`, `RBC`, `Platelets`) in microscopic blood smear images using a trained **YOLOv8** object detector (`best.pt`) paired with an interactive **Streamlit** diagnostic interface.

## 📁 Repository Structure

```text
Blood-Cell-Counter/
├── app.py                                      # Streamlit inference & cell-counting UI
├── best.pt                                     # Trained YOLOv8 detector weights
├── notebooks/yolov8_blood_cell_training.ipynb  # Training & evaluation notebook
├── samples/                                    # Sample blood smear images + label schema
├── requirements.txt
└── LICENSE
```

## 🚀 Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```
