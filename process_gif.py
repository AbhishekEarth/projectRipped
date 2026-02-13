import sys
from PIL import Image, ImageFilter
import json
import os

# Configuration
ASCII_CHARS = " .'`^\",:;Il!i><~+_-?][}{1)(|\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
TARGET_WIDTH = 800
ASPECT_CORRECTION = 0.55
OUTPUT_FILE = "frames.js"
INPUT_FILE = "rotation.gif"

def map_pixels_to_ascii(image):
    """
    Maps pixels to ASCII characters based on brightness.
    Implements Dynamic Thresholding on the Red Channel.
    """
    pixels = image.getdata()
    ascii_str = ""
    
    # Range of brightness for mapping
    range_width = 255 / (len(ASCII_CHARS) - 1)

    for pixel_value in pixels:
        # If RGB, take Red channel. If grayscale (L), take the value directly.
        if isinstance(pixel_value, tuple):
            r = pixel_value[0] # Red channel focus
        else:
            r = pixel_value

        # Map to index
        if r < 30: # Threshold to remove background noise
            index = 0
        else:
            index = int(r / range_width)
            
        if index >= len(ASCII_CHARS):
            index = len(ASCII_CHARS) - 1
            
        ascii_str += ASCII_CHARS[index]
        
    return ascii_str

def process_image(image):
    """
    Resizes, applies filters, and converts to ASCII.
    """
    # 1. Resize with Aspect Correction
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(TARGET_WIDTH * aspect_ratio * ASPECT_CORRECTION)
    resized_image = image.resize((TARGET_WIDTH, new_height))
    
    # 2. Structural Sharpening (Laplacian Filter)
    # Convert to grayscale (L) for processing structure
    grayscale_image = resized_image.convert("L")
    
    # enhancing edges
    sharpened_image = grayscale_image.filter(ImageFilter.Kernel((3, 3), 
         (-1, -1, -1, 
          -1,  9, -1, 
          -1, -1, -1), 1, 0))

    # 3. Convert to ASCII
    ascii_str = map_pixels_to_ascii(sharpened_image)
    
    # Format as lines
    img_width = sharpened_image.width
    ascii_lines = [ascii_str[index:index + img_width] for index in range(0, len(ascii_str), img_width)]
    
    return "\n".join(ascii_lines)

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: {INPUT_FILE} not found. Please place your GIF in this directory.")
        return

    try:
        im = Image.open(INPUT_FILE)
    except Exception as e:
        print(f"Error opening image: {e}")
        return

    frames = []
    frame_count = 0

    print(f"Processing {INPUT_FILE}...")

    try:
        while True:
            # Process current frame
            ascii_frame = process_image(im.copy())
            frames.append(ascii_frame)
            
            frame_count += 1
            im.seek(im.tell() + 1)
    except EOFError:
        pass # End of frames

    print(f"Processed {frame_count} frames.")

    # Export to JS
    js_content = f"const ROTATION_DATA = {json.dumps(frames)};"
    
    with open(OUTPUT_FILE, "w") as f:
        f.write(js_content)
        
    print(f"Successfully saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
