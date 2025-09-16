#!/usr/bin/env python3
"""
Brain Tumor Detection - Prediction Script
This script demonstrates how to use the trained model for making predictions on new images.
"""

import numpy as np
import cv2
from tensorflow.keras.models import load_model
import argparse
import os

# Class names
CLASS_NAMES = ['glioma', 'meningioma', 'notumor', 'pituitary']

def preprocess_image(image_path, target_size=(224, 224)):
    """
    Preprocess an image for prediction
    
    Args:
        image_path (str): Path to the image file
        target_size (tuple): Target size for resizing
        
    Returns:
        numpy.ndarray: Preprocessed image array
    """
    # Read image
    img = cv2.imread(image_path)
    
    if img is None:
        raise ValueError(f"Could not load image from {image_path}")
    
    # Resize image
    img = cv2.resize(img, target_size)
    
    # Normalize pixel values
    img = img / 255.0
    
    # Add batch dimension
    img = np.expand_dims(img, axis=0)
    
    return img

def predict_image(model_path, image_path):
    """
    Make prediction on a single image
    
    Args:
        model_path (str): Path to the trained model
        image_path (str): Path to the image to predict
        
    Returns:
        tuple: (predicted_class, confidence, all_probabilities)
    """
    # Load model
    try:
        model = load_model(model_path)
        print(f"Model loaded from {model_path}")
    except Exception as e:
        print(f"Error loading model: {e}")
        return None, None, None
    
    # Preprocess image
    try:
        processed_img = preprocess_image(image_path)
        print(f"Image processed: {image_path}")
    except Exception as e:
        print(f"Error processing image: {e}")
        return None, None, None
    
    # Make prediction
    predictions = model.predict(processed_img)
    
    # Get predicted class and confidence
    predicted_class_idx = np.argmax(predictions[0])
    predicted_class = CLASS_NAMES[predicted_class_idx]
    confidence = predictions[0][predicted_class_idx]
    
    return predicted_class, confidence, predictions[0]

def main():
    """Main function"""
    parser = argparse.ArgumentParser(description='Brain Tumor Detection Prediction')
    parser.add_argument('--model', '-m', type=str, default='brain_tumor_model.h5',
                        help='Path to the trained model file')
    parser.add_argument('--image', '-i', type=str, required=True,
                        help='Path to the image to predict')
    
    args = parser.parse_args()
    
    # Check if files exist
    if not os.path.exists(args.model):
        print(f"Error: Model file '{args.model}' not found!")
        print("Please train the model first using the Jupyter notebook.")
        return
    
    if not os.path.exists(args.image):
        print(f"Error: Image file '{args.image}' not found!")
        return
    
    # Make prediction
    predicted_class, confidence, all_probs = predict_image(args.model, args.image)
    
    if predicted_class is not None:
        print(f"\n=== Prediction Results ===")
        print(f"Image: {args.image}")
        print(f"Predicted Class: {predicted_class}")
        print(f"Confidence: {confidence:.4f} ({confidence*100:.2f}%)")
        print(f"\nAll Probabilities:")
        for i, class_name in enumerate(CLASS_NAMES):
            print(f"  {class_name}: {all_probs[i]:.4f} ({all_probs[i]*100:.2f}%)")
    else:
        print("Prediction failed!")

if __name__ == "__main__":
    main()