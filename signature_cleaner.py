import sys
from PIL import Image, ImageOps

def clean_signature(image_path):
    """
    Enhances a phone-scanned signature by removing gray background
    and making it high-contrast black and transparent/white.
    Ideal for IBPS and UPSC uploads.
    """
    img = Image.open(image_path).convert("L") # Convert to grayscale
    
    # Increase contrast
    img = ImageOps.autocontrast(img, cutoff=2)
    
    # Thresholding to make it purely black and white
    threshold = 150
    img = img.point(lambda p: 255 if p > threshold else 0)
    
    img.save("cleaned_signature.png")
    print("Signature cleaned! Saved as cleaned_signature.png")
    print("Need to resize this to 20KB? Use: https://docset.in/tools/signature-resizer")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python signature_cleaner.py <signature_image>")
    else:
        clean_signature(sys.argv[1])
