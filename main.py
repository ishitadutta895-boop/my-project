from PIL import Image, ImageDraw, ImageFont

# Create Pinterest size image (1000x1500)
width = 1000
height = 1500
background_color = (245, 235, 220)  # soft beige aesthetic

image = Image.new("RGB", (width, height), background_color)
draw = ImageDraw.Draw(image)

# Your quote text
quote = "Your Silent Grind Will Be Loud One Day"

# Try loading a font (will use default if not found)
try:
    font = ImageFont.truetype("arial.ttf", 80)
except:
    font = ImageFont.load_default()

# Center text
text_width, text_height = draw.textsize(quote, font=font)
position = ((width - text_width) / 2, (height - text_height) / 2)

draw.text(position, quote, fill=(40, 40, 40), font=font)

# Save image
image.save("pinterest_post.png")

print("Pinterest image created successfully!")
