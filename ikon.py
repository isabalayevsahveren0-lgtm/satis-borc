from PIL import Image, ImageDraw
for s in (192, 512):
    im = Image.new('RGB', (s, s), '#1f7a4d')
    d = ImageDraw.Draw(im)
    d.ellipse((s*0.25, s*0.25, s*0.75, s*0.75), fill='white')
    im.save(f'icon-{s}.png')