# Brain Tumor Detection using CNN

A deep learning project that classifies brain MRI images to detect different types of brain tumors using Convolutional Neural Networks (CNN).

## Overview

This project implements a CNN model to classify brain MRI scans into four categories:
- Glioma
- Meningioma  
- Pituitary tumor
- No tumor

The model achieves **94.13% accuracy** on the test dataset.

## Dataset

The dataset contains MRI images organized into training and testing sets:
- **Training**: 5,712 images
- **Testing**: 1,311 images

Each category is balanced across both training and testing sets.

## Model Architecture

The CNN model consists of:
- 3 Convolutional layers with increasing filters (32, 64, 128)
- MaxPooling layers after each convolution
- Batch Normalization for stable training
- Dropout layers to prevent overfitting
- Dense layers with 256 neurons
- Output layer with 4 classes (softmax activation)

## Key Features

- **Data Augmentation**: Rotation, shifting, shearing, zooming, and horizontal flipping
- **Image Preprocessing**: Resize to 224x224 pixels and normalization
- **Regularization**: Dropout and Batch Normalization
- **Optimization**: Adam optimizer with learning rate of 0.0001
- **Training**: 50 epochs with validation split

## Results

- **Test Accuracy**: 94.13%
- **Model Performance**: Excellent convergence with minimal overfitting
- **Training History**: Steady improvement across epochs

## Files Description

- `braintumour.ipynb`: Main Jupyter notebook containing the complete implementation
- `requirements.txt`: List of required Python packages
- `predict.py`: Script for making predictions on new images
- `setup.py`: Setup script to install dependencies and check environment
- `README.md`: Project documentation
- `LICENSE`: MIT license file
- `CONTRIBUTING.md`: Guidelines for contributing to the project
- `CONFIG.md`: Configuration and setup details
- `.gitignore`: Git ignore file for excluding unnecessary files
- `archive/`: Contains the dataset
  - `Training/`: Training images organized by category
  - `Testing/`: Test images organized by category

## Requirements

```
matplotlib
numpy
opencv-python
pandas
scikit-learn
seaborn
tensorflow
```

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/brain-tumor-detection.git
cd brain-tumor-detection
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Run the Jupyter notebook:
```bash
jupyter notebook braintumour.ipynb
```

## Usage

### Training the Model
1. **Data Loading**: The notebook loads and preprocesses MRI images from the dataset
2. **Model Training**: Train the CNN model with data augmentation
3. **Evaluation**: Test the model performance and generate predictions
4. **Visualization**: View training history and confusion matrix

### Making Predictions
After training, you can use the prediction script to classify new images:

```bash
python predict.py --image path/to/your/image.jpg --model brain_tumor_model.h5
```

### Quick Setup
Run the setup script to install dependencies and check your environment:

```bash
python setup.py
```

## Model Performance

The model shows excellent performance with:
- High accuracy on both training and validation sets
- Good generalization to test data
- Minimal overfitting due to regularization techniques

## Future Improvements

- Implement transfer learning with pre-trained models (ResNet, VGG, etc.)
- Add more data augmentation techniques
- Experiment with different architectures
- Deploy the model as a web application
- Add explainability features (Grad-CAM, LIME)

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## License

This project is licensed under the MIT License.

## Acknowledgments

- Dataset source: Brain MRI Images for Brain Tumor Detection
- TensorFlow/Keras documentation
- Medical imaging research community