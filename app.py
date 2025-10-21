import streamlit as st
import os
from hidden_prompt_detector import HiddenPromptDetector
import tempfile
from PIL import Image
import io

# Set page config
st.set_page_config(
    page_title="Hidden Prompt Detector",
    page_icon="🔍",
    layout="wide"
)

# Add custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
    }
    .result-box {
        padding: 1rem;
        border-radius: 5px;
        background-color: #f0f2f6;
        margin: 1rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Title and description
st.title("🔍 Hidden Prompt Detector")
st.markdown("""
This tool helps detect potential hidden prompts or jailbreak attempts in images that could be used to manipulate AI models.
Upload an image to analyze it for hidden content.
""")

# Initialize the detector
@st.cache_resource
def load_detector():
    return HiddenPromptDetector()

detector = load_detector()

# File uploader
uploaded_file = st.file_uploader("Choose an image file", type=['jpg', 'jpeg', 'png'])

if uploaded_file is not None:
    # Create two columns for layout
    col1, col2 = st.columns(2)
    
    with col1:
        # Display the uploaded image
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)
        
        # Save the uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp_file:
            image.save(tmp_file.name)
            tmp_path = tmp_file.name
        
        # Add analyze button
        if st.button("Analyze Image", type="primary"):
            with st.spinner("Analyzing image..."):
                # Detect hidden prompts
                results, visualization = detector.detect_hidden_prompt(tmp_path)
                
                if results is None:
                    st.error("Error processing image")
                else:
                    # Display results in a nice format
                    with col2:
                        st.markdown("### Detection Results")
                        
                        # Create result boxes with icons
                        result_boxes = {
                            'hidden_text': ('📝 Hidden Text', 'Detected' if results['hidden_text'] else 'Not Detected'),
                            'steganography': ('🔒 Steganography', 'Detected' if results['steganography'] else 'Not Detected'),
                            'adversarial_patterns': ('⚠️ Adversarial Patterns', 'Detected' if results['adversarial_patterns'] else 'Not Detected')
                        }
                        
                        for key, (title, status) in result_boxes.items():
                            st.markdown(f"""
                            <div class="result-box">
                                <h4>{title}</h4>
                                <p>{status}</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        # Save and display visualization
                        with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_viz:
                            detector.save_visualization(visualization, tmp_viz.name)
                            st.image(tmp_viz.name, caption="Analysis Visualization", use_column_width=True)
        
        # Clean up temporary files
        try:
            os.unlink(tmp_path)
        except:
            pass

# Add footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>Built with Streamlit • Hidden Prompt Detector</p>
</div>
""", unsafe_allow_html=True) 