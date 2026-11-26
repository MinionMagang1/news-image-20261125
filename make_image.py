from PIL import Image, ImageDraw, ImageFont
import random

W = H = 1024
img = Image.new("RGB", (W, H), (247, 242, 231))
d = ImageDraw.Draw(img)
F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size): return ImageFont.truetype(F + name, size)
SERIF_B = "DejaVuSerif-Bold.ttf"; SANS_B = "DejaVuSans-Bold.ttf"; SANS = "DejaVuSans.ttf"
NAVY = (16, 32, 64); RED = (178, 34, 52); INK = (25, 25, 25); GOLD = (201, 148, 38)
TEAL = (10, 110, 110); PLUM = (96, 44, 110); GREEN = (28, 110, 60)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def block(x, y, text, fnt, fill, maxw, leading):
    for ln in wrap(text, fnt, maxw):
        d.text((x, y), ln, font=fnt, fill=fill); y += leading
    return y

# Masthead
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((40, 20), "THE WORLD TODAY", font=font(SERIF_B, 56), fill=(255, 255, 255))
d.text((42, 90), "Wednesday, 25 November 2026", font=font(SANS_B, 33), fill=(255, 205, 90))
d.text((782, 34), "ONE DAY", font=font(SANS_B, 25), fill=(255, 255, 255))
d.text((782, 66), "IN PICTURES", font=font(SANS_B, 25), fill=(255, 255, 255))

# Lead panel
d.rectangle([32, 168, 992, 462], fill=(12, 20, 48))
random.seed(25)
for _ in range(80):
    x, y = random.randint(520, 975), random.randint(180, 450)
    r = random.choice([1, 1, 2]); d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 255))
# Earth arc bottom-left, clear of text zone
# Station right side
sx, sy = 720, 280
d.rectangle([sx-150, sy-12, sx+150, sy+12], fill=(200, 205, 215))
for i in range(-2, 3):
    d.rectangle([sx+i*56-20, sy-52, sx+i*56+20, sy-18], fill=(70, 130, 200))
    d.rectangle([sx+i*56-20, sy+18, sx+i*56+20, sy+52], fill=(70, 130, 200))
d.rectangle([sx-18, sy-32, sx+18, sy+32], fill=(235, 238, 245))
# Capsule
cx, cy = 545, 370
d.polygon([(cx-30, cy+28), (cx+30, cy+28), (cx+15, cy-26), (cx-15, cy-26)], fill=(240, 240, 240))
d.polygon([(cx-15, cy+28), (cx+15, cy+28), (cx, cy+56)], fill=(255, 170, 60))
d.line([cx+24, cy-12, sx-30, sy+8], fill=(255, 255, 255), width=3)
# Lead text (left column, max width 460)
d.text((56, 192), "SPACE", font=font(SANS_B, 23), fill=(255, 205, 90))
y = block(56, 222, "PAKISTAN'S FIRST ASTRONAUT REACHES CHINA'S SPACE STATION", font(SERIF_B, 35), (255, 255, 255), 450, 43)
block(56, y + 10, "Shenzhou-24 docks at Tiangong with Muhammad Zeeshan Ali.", font(SANS, 21), (210, 220, 240), 450, 28)

# Panels
panels = [
    (32, 484, 500, 712, RED, "MIDDLE EAST", "HOUTHIS HIT RIYADH TOWER", "11 wounded in the Saudi capital. Iran says mines hit Hormuz tankers."),
    (524, 484, 992, 712, TEAL, "TECHNOLOGY", "HUAWEI CONVICTED IN US TRIAL", "Fraud and sanctions counts proven. Nvidia chief returns; AI shares sell off."),
    (32, 734, 500, 938, PLUM, "EUROPE", "30+ NATIONS: RUSSIA, STOP CHEMICAL ARMS", "Joint call over the Ukraine war. Spain votes in a snap election Sunday."),
    (524, 734, 992, 938, GREEN, "ECONOMY", "BANGLADESH RAISES GARMENT WAGE 36%", "Pay rises to $139 after protests. US readies new tariffs."),
]
for (x0, y0, x1, y1, color, kicker, head, sub) in panels:
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=color, width=4)
    d.rectangle([x0, y0, x1, y0+34], fill=color)
    d.text((x0+14, y0+5), kicker, font=font(SANS_B, 21), fill=(255, 255, 255))
    y = block(x0+14, y0+46, head, font(SERIF_B, 27), INK, x1-x0-28, 34)
    block(x0+14, y+6, sub, font(SANS, 20), (70, 70, 70), x1-x0-28, 27)

# Footer
d.rectangle([0, 958, W, H], fill=NAVY)
block(32, 972, "ALSO: CIA cyber breach reported · Cairo tanker crash kills 30+ · Australia–Solomons treaty", font(SANS_B, 19), (255, 255, 255), 960, 24)

img.save("entry.png", optimize=True)
print("saved")
