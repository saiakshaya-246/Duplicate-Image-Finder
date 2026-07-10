import streamlit as st
from PIL import Image
import imagehash
import itertools

# Set up the web page title
st.set_page_config(page_title="Image Duplicate Detector", layout="wide")
st.title("📸 Image Duplicate & Similarity Detector")
st.write("Upload a batch of images to find duplicates and visually similar files.")

# --- Helper Functions ---

def calculate_similarity(hash1, hash2):
    """Calculates similarity percentage based on Hamming Distance (64-bit hash)"""
    hamming_dist = hash1 - hash2
    similarity = (1 - (hamming_dist / 64.0)) * 100
    return similarity

# --- UI Components ---

# 1. Sidebar settings for flexibility
st.sidebar.header("Settings")
threshold = st.sidebar.slider(
    "Similarity Threshold (%)", 
    min_value=50, 
    max_value=100, 
    value=85, 
    step=5,
    help="Images with similarity higher than this percentage will be flagged."
)

# 2. File Uploader widget
uploaded_files = st.file_uploader(
    "Upload Images", 
    type=["jpg", "jpeg", "png", "webp"], 
    accept_multiple_files=True
)

# --- Core Processing Logic ---

if uploaded_files:
    # Alert user if they only uploaded one image
    if len(uploaded_files) < 2:
        st.warning("Please upload 2 or more images to run a comparison.")
    else:
        st.subheader("Processing Images...")
        
        # Dictionary to store image names and their generated hashes
        image_data = {}
        
        # Step A: Loop through all files and generate hashes
        for uploaded_file in uploaded_files:
            try:
                # Open image and convert to RGB (handles transparency in PNGs)
                img = Image.open(uploaded_file).convert("RGB")
                
                # Generate Perceptual Hash (pHash)
                img_hash = imagehash.phash(img)
                
                # Store both the image object and its hash
                image_data[uploaded_file.name] = {
                    "image": img,
                    "hash": img_hash
                }
            except Exception as e:
                st.error(f"Error loading {uploaded_file.name}: {e}")

        st.success("All images hashed successfully! Finding matches...")
        
        # Step B: Compare every image pair uniquely using itertools
        matches_found = False
        image_names = list(image_data.keys())
        
        for name1, name2 in itertools.combinations(image_names, 2):
            hash1 = image_data[name1]["hash"]
            hash2 = image_data[name2]["hash"]
            
            # Calculate score
            similarity_score = calculate_similarity(hash1, hash2)
            
            # Step C: If similarity meets user threshold, display side-by-side
            if similarity_score >= threshold:
                matches_found = True
                
                # Create a visually pleasing container for each match
                with st.container():
                    st.markdown(f"### 🤝 Match Found: **{similarity_score:.1f}% Similarity**")
                    
                    # Create two columns to show images side-by-side
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.image(image_data[name1]["image"], caption=name1, use_container_width=True)
                    
                    with col2:
                        st.image(image_data[name2]["image"], caption=name2, use_container_width=True)
                    
                    st.divider() # Simple line break between different matches

        # If no pairs crossed the threshold
        if not matches_found:
            st.info("No duplicate or highly similar images found based on your threshold.")
