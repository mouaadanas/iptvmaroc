from PIL import Image, ImageDraw, ImageFont
import os

# Create a simple logo for GreatShowTV
width, height = 1024, 1024
img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# Draw a TV screen shape with neon glow effect
tv_rect = [150, 250, 874, 650]
# Outer glow
for i in range(20, 0, -1):
    alpha = int(255 * (i / 20) * 0.3)
    draw.rectangle([tv_rect[0]-i*2, tv_rect[1]-i*2, tv_rect[2]+i*2, tv_rect[3]+i*2], 
                   outline=(100, 50, 255, alpha), width=2)

# Main TV screen
draw.rectangle(tv_rect, fill=(20, 10, 40, 255), outline=(150, 100, 255, 255), width=8)

# Draw "GS" text in the center
try:
    font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 200)
except:
    font = ImageFont.load_default()

text = "GS"
bbox = draw.textbbox((0, 0), text, font=font)
text_width = bbox[2] - bbox[0]
text_height = bbox[3] - bbox[1]
text_x = (width - text_width) // 2
text_y = (height - text_height) // 2 - 50

# Text glow
for i in range(10, 0, -1):
    alpha = int(255 * (i / 10) * 0.5)
    draw.text((text_x, text_y), text, font=font, fill=(255, 100, 200, alpha))

# Main text
draw.text((text_x, text_y), text, font=font, fill=(255, 200, 255, 255))

# Save the logo
os.makedirs('/vercel/sandbox/assets', exist_ok=True)
img.save('/vercel/sandbox/assets/GreatShowTV_logo.png')
print("✅ Logo created at /vercel/sandbox/assets/GreatShowTV_logo.png")
