#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import os

# Create a 512x512 white image
img = Image.new('RGB', (512, 512), 'white')
draw = ImageDraw.Draw(img)

# Try to use a bold sans-serif font
try:
    # Try Arial Bold first
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 72)
except:
    try:
        # Try Helvetica Bold
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 72)
    except:
        # Fallback to default
        font = ImageFont.load_default()

# Suits font (for ♠ and ♣)
try:
    suits_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Unicode.ttf", 72)
except:
    suits_font = font

# Calculate text positioning
text = "BlackJack"
center_y = 256

# Draw the text with suits replacing 'a's
# "Bl♠ck"
x_pos = 80
draw.text((x_pos, center_y), "Bl", fill='black', font=font, anchor="lm")
x_pos += 70
draw.text((x_pos, center_y), "♠", fill='black', font=suits_font, anchor="lm")
x_pos += 50
draw.text((x_pos, center_y), "ck", fill='black', font=font, anchor="lm")

# "J♣ck"
x_pos = 280
draw.text((x_pos, center_y), "J", fill='black', font=font, anchor="lm")
x_pos += 50
draw.text((x_pos, center_y), "♣", fill='black', font=suits_font, anchor="lm")
x_pos += 50
draw.text((x_pos, center_y), "ck", fill='black', font=font, anchor="lm")

# Save the image
output_path = "/Users/moltyvaldivia/.openclaw/workspace/blackjack-premium/bot-profile.png"
img.save(output_path, 'PNG')
print(f"Profile picture saved to: {output_path}")
