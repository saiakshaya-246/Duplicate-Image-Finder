# Image Duplicate & Similarity Detector

A fast, web-based tool built in Python to scan folders, detect duplicate files, and find visually similar images. 

Using Perceptual Image Hashing (pHash), it looks at the actual structure of the image rather than the file size. This means it can catch duplicates even if they have been resized, compressed, or lightly edited.



##  Features
1. **Smart Matching:** Finds duplicates even if the format changes (e.g., JPEG vs. PNG).
2. **Adjustable Threshold:** Tweak the matching sensitivity slider on the fly.
3. **Side-by-Side View:** Displays matching image pairs next to each other inside clean UI cards.
4. **Format Support:** Works with .jpg, .jpeg, .png, and .webp.



##  How It Works (Simply Put)
1. **Downscale & Grayscale:** The image is shrunk and stripped of color to focus purely on shapes.
2. **Frequency Map (pHash):** A math formula breaks the image down into low-frequency patterns.
3. **Fingerprint:** A unique 64-bit string is generated for the image structure.
4. **Comparison:** The app compares these fingerprints. The closer they match, the higher the similarity percentage.


## Installation & Run

1. Install the required Python libraries:
   pip install streamlit pillow imagehash
  

2. Run the application:
   python -m streamlit run app.py
 

3. Open your browser to `http://localhost:8501` to use it.


##  Quick Guide
* 100% Similarity: Finds exact duplicate files.
* 90% - 95% Similarity:Finds the same image saved in different sizes or qualities.
* 75% - 85% Similarity: Finds images with different color filters or text overlays.
