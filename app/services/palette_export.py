from PIL import Image, ImageDraw, ImageFont
import io

def generate_palette_png(hex_codes):
    # Box size and spacing
    box_size = 80
    padding = 20
    label_height = 20

    width = (box_size + padding) * len(hex_codes) + padding
    height = box_size + label_height + padding * 2

    # Create image
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)

    # Optional: load a monospace font
    try:
        font = ImageFont.truetype("arial.ttf", 16)
    except:
        font = ImageFont.load_default()

    # Draw each color box + label
    x = padding
    for hex_code in hex_codes:
        # Draw color box
        draw.rectangle(
            [x, padding, x + box_size, padding + box_size],
            fill=hex_code
        )

        # Draw hex label
        draw.text(
            (x, padding + box_size + 5),
            hex_code,
            fill="black",
            font=font
        )

        x += box_size + padding

    # Save to bytes
    img_bytes = io.BytesIO()
    img.save(img_bytes, format="PNG")
    img_bytes.seek(0)

    return img_bytes
