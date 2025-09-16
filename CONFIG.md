# Brain Tumor Detection - Project Configuration

## Dataset Structure
```
archive/
├── Training/
│   ├── glioma/
│   ├── meningioma/
│   ├── notumor/
│   └── pituitary/
└── Testing/
    ├── glioma/
    ├── meningioma/
    ├── notumor/
    └── pituitary/
```

## Model Parameters
- **Input Shape**: (224, 224, 3)
- **Number of Classes**: 4
- **Batch Size**: 32
- **Epochs**: 50
- **Learning Rate**: 0.0001
- **Optimizer**: Adam
- **Loss Function**: Categorical Crossentropy

## Data Augmentation Parameters
- **Rotation Range**: 20°
- **Width/Height Shift**: 20%
- **Shear Range**: 20%
- **Zoom Range**: 20%
- **Horizontal Flip**: Enabled

## Hardware Requirements
- **Minimum RAM**: 8GB
- **Recommended RAM**: 16GB+
- **GPU**: NVIDIA GPU with CUDA support (recommended)
- **Storage**: 2GB+ free space

## Environment Setup
1. Python 3.7+
2. TensorFlow/Keras 2.x
3. CUDA (for GPU acceleration)
4. Required packages listed in requirements.txt

## Notes
- The dataset paths in the notebook may need to be updated based on your local setup
- Training time varies based on hardware (GPU recommended)
- Model achieves ~94% accuracy on test set