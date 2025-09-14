"""
Additional helper module to create a simple icon for the TimeTracker app
"""

import os
from PIL import Image, ImageDraw

def create_icon():
    # Create a 256x256 image with transparent background
    img = Image.new('RGBA', (256, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a clock-like circle
    clock_color = (31, 106, 165, 255)  # Blue color
    draw.ellipse((20, 20, 236, 236), outline=clock_color, width=8)
    
    # Draw clock hands
    center = (128, 128)
    # Hour hand
    draw.line((center, (128, 70)), fill=clock_color, width=8)
    # Minute hand
    draw.line((center, (170, 128)), fill=clock_color, width=6)
    # Second hand
    draw.line((center, (128, 200)), fill=(191, 97, 106, 255), width=4)  # Red color
    
    # Draw center circle
    draw.ellipse((123, 123, 133, 133), fill=clock_color)
    
    # Save the icon
    icon_path = os.path.join(os.getcwd(), "timetracker_icon.ico")
    img.save(icon_path, format='ICO', sizes=[(256, 256)])
    
    return icon_path

if __name__ == "__main__":
    icon_path = create_icon()
    print(f"Icon created at: {icon_path}")