# Cats vs Dogs Image Classifier

## Project Overview

This project is a Deep Learning-based image classification system that classifies images as either Cat or Dog using a Convolutional Neural Network (CNN) built with TensorFlow and Keras.

The model was trained on the Dogs vs Cats dataset and can predict the class of a new image through a prediction script or a Streamlit web application.

---

## Features

* Image classification using CNN
* Data preprocessing and normalization
* Train/Test dataset splitting
* Model training and evaluation
* Save and load trained models
* Predict custom images
* Streamlit web application for real-time predictions

---

## Technologies Used

* Python
* TensorFlow
* Keras
* NumPy
* Pillow (PIL)
* Streamlit

---

## Dataset

The dataset contains images of cats and dogs that were divided into training and testing sets.

### Dataset Structure

```text
dataset/
│
├── train/
│   ├── cats/
│   └── dogs/
│
└── test/
    ├── cats/
    └── dogs/
```

---

## Model Architecture

The CNN architecture consists of:

* Conv2D (32 filters)
* MaxPooling2D
* Conv2D (64 filters)
* MaxPooling2D
* Conv2D (128 filters)
* MaxPooling2D
* Flatten Layer
* Dense Layer (128 neurons)
* Output Layer (Sigmoid Activation)

### Training Configuration

* Optimizer: Adam
* Loss Function: Binary Crossentropy
* Evaluation Metric: Accuracy

---

## Results

| Metric              | Value  |
| ------------------- | ------ |
| Training Accuracy   | 92.25% |
| Validation Accuracy | 71.75% |

The model successfully learned to distinguish between cat and dog images and achieved strong training performance.

---

## Screenshots

### Training Process

(Add training output screenshot here)

### Cat Prediction

(Add cat prediction screenshot here)

### Dog Prediction

(Add dog prediction screenshot here)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Cats-vs-Dogs-Classifier.git
cd Cats-vs-Dogs-Classifier
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Training Script

```bash
python train.py
```

---

## Running Predictions

```bash
python predict.py
```

Enter the image path when prompted.

---

## Running the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser and allow users to upload images for prediction.

---
<img width="1600" height="831" alt="image" src="https://github.com/user-attachments/assets/689ba54c-d352-492f-a151-69a73f277677" />

<img width="1600" height="874" alt="image" src="https://github.com/user-attachments/assets/8f6b3ae5-29f8-4aae-9f95-ca0185cc3555" />

<img width="1600" height="830" alt="image" src="https://github.com/user-attachments/assets/24106373-4dc6-476f-8b76-dd0896034a7a" />

<img width="1600" height="879" alt="image" src="https://github.com/user-attachments/assets/c4bb179b-2c27-4cb6-9d61-ebd47fb5e984" />


## Future Improvements

* Data Augmentation
* Transfer Learning using ResNet50 or MobileNet
* Improved Model Accuracy
* Cloud Deployment
* Real-Time Webcam Classification

---

## Author

Developed as a Deep Learning project to explore Computer Vision, Convolutional Neural Networks, and Image Classification using TensorFlow and Keras.
