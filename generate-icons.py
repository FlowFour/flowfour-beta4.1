from PIL import Image, ImageDraw, ImageFont
import os

def make_icon(size):
    img = Image.new('RGB', (size, size), '#0D3B38')
    draw = ImageDraw.Draw(img)
    # Draw F4 text
    font_size = int(size * 0.55)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    # F in white
    f_x = int(size * 0.08)
    draw.text((f_x, size*0.18), "F", fill='#FFFFFF', font=font)
    # 4 in mint
    draw.text((int(size*0.52), size*0.18), "4", fill='#02C39A', font=font)
    # bottom line
    draw.rectangle([int(size*0.08), int(size*0.88), int(size*0.92), int(size*0.92)], fill='#02C39A')
    img.save(f'/home/claude/flowfour/icon-{size}.png')
    print(f"icon-{size}.png done")

make_icon(192)
make_icon(512)
