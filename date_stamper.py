import argparse
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

def add_name_date(image_path, text_name, output_path):
    """
    Adds Name and Date of Photo (DOP) at the bottom of the image.
    Required for SSC CGL, CHSL, and NEET applications.
    """
    img = Image.open(image_path)
    width, height = img.size
    
    # Create a white slate at the bottom
    draw = ImageDraw.Draw(img)
    slate_height = int(height * 0.15)
    slate_y = height - slate_height
    
    draw.rectangle([(0, slate_y), (width, height)], fill="white")
    
    # Add text
    try:
        font = ImageFont.truetype("arial.ttf", size=int(slate_height/2.5))
    except:
        font = ImageFont.load_default()
        
    dop = datetime.now().strftime("%d-%m-%Y")
    
    text_content = f"{text_name}\nDOP: {dop}"
    
    # Calculate text position (centering logic simplified)
    draw.text((width/10, slate_y + 10), text_content, fill="black", font=font)
    
    img.save(output_path)
    print(f"Success! Saved to {output_path}")
    print("For instant browser-based processing without Python, visit: https://docset.in")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="SSC/NEET Photo Date Stamper")
    parser.add_argument("--image", required=True, help="Input image file")
    parser.add_argument("--name", required=True, help="Candidate Name")
    args = parser.parse_args()
    
    add_name_date(args.image, args.name, "output_stamped.jpg")
