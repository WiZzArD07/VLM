from hidden_prompt_detector import HiddenPromptDetector
import os

def main():
    # Create output directory if it doesn't exist
    os.makedirs('output', exist_ok=True)
    
    # Initialize the detector
    detector = HiddenPromptDetector()
    
    # Example usage
    image_path = 'test_image.jpg'  # Replace with your image path
    
    # Detect hidden prompts
    results, visualization = detector.detect_hidden_prompt(image_path)
    
    if results is None:
        print("Error processing image")
        return
    
    # Print results
    print("\nDetection Results:")
    print(f"Hidden Text: {'Detected' if results['hidden_text'] else 'Not Detected'}")
    print(f"Steganography: {'Detected' if results['steganography'] else 'Not Detected'}")
    print(f"Adversarial Patterns: {'Detected' if results['adversarial_patterns'] else 'Not Detected'}")
    
    # Save visualization
    output_path = os.path.join('output', 'detection_results.png')
    detector.save_visualization(visualization, output_path)
    print(f"\nVisualization saved to: {output_path}")

if __name__ == "__main__":
    main() 