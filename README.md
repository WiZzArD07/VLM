# Hidden Prompt Detector

This project implements a system to detect potential hidden prompts or jailbreak attempts in images that could be used to manipulate AI models like ChatGPT, LLaMA, etc.

## Features

- Detects hidden text in images using OCR and pattern analysis
- Identifies potential steganography using bit analysis
- Detects adversarial patterns using deep learning features
- Generates visualizations of detection results
- Supports both CPU and GPU processing

## Installation

1. Clone this repository
2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Place your test image in the project directory
2. Update the image path in `example.py`
3. Run the example script:
```bash
python example.py
```

The script will:
- Process the image
- Detect potential hidden prompts
- Generate a visualization
- Save the results in the `output` directory

## How it Works

The system uses multiple detection techniques:

1. **Visual Feature Analysis**: Uses ResNet50 to extract and analyze visual features
2. **Text Detection**: Uses edge detection and pattern analysis to find hidden text
3. **Steganography Detection**: Analyzes least significant bits for hidden data
4. **Adversarial Pattern Detection**: Uses deep learning features to identify suspicious patterns

## Project Structure

- `hidden_prompt_detector.py`: Main detector implementation
- `example.py`: Example usage script
- `requirements.txt`: Project dependencies
- `output/`: Directory for saving detection results

## Requirements

- Python 3.7+
- PyTorch
- OpenCV
- Transformers
- Other dependencies listed in requirements.txt

## Note

This is a security-focused tool designed to help identify potential adversarial inputs. The detection thresholds can be adjusted based on your specific needs. 