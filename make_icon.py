from PIL import Image

img = Image.open("Untitled2.png").convert("RGBA")

# Crop the image into a square
w, h = img.size
side = min(w, h)
left = (w - side) // 2
top = (h - side) // 2

img = img.crop((left, top, left + side, top + side))

# Generate Windows icon
img.save(
    "mahvenpi.ico",
    format="ICO",
    sizes=[
        (16, 16),
        (24, 24),
        (32, 32),
        (48, 48),
        (64, 64),
        (128, 128),
        (256, 256)
    ]
)

print("MahvenPi icon created successfully!")