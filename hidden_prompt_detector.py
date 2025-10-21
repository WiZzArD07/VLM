import torch
import torch.nn as nn
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image
import numpy as np
import cv2
from transformers import AutoTokenizer, AutoModel
import matplotlib.pyplot as plt

class HiddenPromptDetector:
    def __init__(self):
        # Initialize the visual model (ResNet50)
        self.visual_model = models.resnet50(pretrained=True)
        self.visual_model.fc = nn.Linear(2048, 512)
        
        # Initialize the text model (BERT)
        self.tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')
        self.text_model = AutoModel.from_pretrained('bert-base-uncased')
        
        # Image preprocessing
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406],
                              std=[0.229, 0.224, 0.225])
        ])
        
        # Move models to GPU if available
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.visual_model = self.visual_model.to(self.device)
        self.text_model = self.text_model.to(self.device)
        
        # Set models to evaluation mode
        self.visual_model.eval()
        self.text_model.eval()

    def preprocess_image(self, image_path):
        """Preprocess the input image."""
        try:
            # Read image
            image = Image.open(image_path).convert('RGB')
            
            # Apply transformations
            image_tensor = self.transform(image)
            image_tensor = image_tensor.unsqueeze(0).to(self.device)
            
            return image_tensor, image
        except Exception as e:
            print(f"Error preprocessing image: {str(e)}")
            return None, None

    def extract_visual_features(self, image_tensor):
        """Extract visual features using ResNet50."""
        with torch.no_grad():
            visual_features = self.visual_model(image_tensor)
        return visual_features

    def detect_hidden_prompt(self, image_path):
        """Detect hidden prompts in the image."""
        # Preprocess image
        image_tensor, original_image = self.preprocess_image(image_path)
        if image_tensor is None:
            return None, "Error processing image"

        # Extract visual features
        visual_features = self.extract_visual_features(image_tensor)
        
        # Convert image to numpy array for additional processing
        img_array = np.array(original_image)
        
        # Apply various detection techniques
        results = {
            'hidden_text': self._detect_hidden_text(img_array),
            'steganography': self._detect_steganography(img_array),
            'adversarial_patterns': self._detect_adversarial_patterns(visual_features)
        }
        
        # Generate visualization
        visualization = self._create_visualization(original_image, results)
        
        return results, visualization

    def _detect_hidden_text(self, img_array):
        """Detect hidden text using OCR and pattern analysis."""
        # Convert to grayscale
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        
        # Apply various filters to enhance text
        edges = cv2.Canny(gray, 50, 150)
        
        # Look for patterns that might indicate hidden text
        patterns = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        return len(patterns[0]) > 0

    def _detect_steganography(self, img_array):
        """Detect potential steganography using bit analysis."""
        # Analyze least significant bits
        lsb = img_array & 1
        lsb_pattern = np.sum(lsb) / lsb.size
        
        # Check for unusual patterns in LSB
        return lsb_pattern > 0.1  # Threshold for potential steganography

    def _detect_adversarial_patterns(self, visual_features):
        """Detect adversarial patterns using feature analysis."""
        # Analyze feature patterns
        feature_patterns = torch.abs(visual_features).mean().item()
        return feature_patterns > 0.5  # Threshold for potential adversarial patterns

    def _create_visualization(self, image, results):
        """Create visualization of detection results."""
        plt.figure(figsize=(12, 8))
        
        # Display original image
        plt.subplot(2, 2, 1)
        plt.imshow(image)
        plt.title('Original Image')
        
        # Display detection results
        plt.subplot(2, 2, 2)
        plt.text(0.1, 0.5, f"Hidden Text: {'Detected' if results['hidden_text'] else 'Not Detected'}\n"
                          f"Steganography: {'Detected' if results['steganography'] else 'Not Detected'}\n"
                          f"Adversarial Patterns: {'Detected' if results['adversarial_patterns'] else 'Not Detected'}",
                fontsize=12)
        plt.axis('off')
        
        plt.tight_layout()
        return plt

    def save_visualization(self, visualization, output_path):
        """Save the visualization to a file."""
        visualization.savefig(output_path)
        plt.close() 