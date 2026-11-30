from PIL import Image, ImageOps
import sys
src, out = sys.argv[1], sys.argv[2]
def go(f, name, ratio, width, cx=.5, cy=.5):
    im = ImageOps.exif_transpose(Image.open(f'{src}/{f}')).convert('RGB')
    w, h = im.size
    if w / h > ratio: nw, nh = round(h * ratio), h
    else: nw, nh = w, round(w / ratio)
    x, y = round((w - nw) * cx), round((h - nh) * cy)
    im = im.crop((x, y, x + nw, y + nh))
    if nw > width: im = im.resize((width, round(width / ratio)), Image.LANCZOS)
    im.save(f'{out}/{name}.webp', quality=78, method=6)
    print(name, im.size)
go('gm-3568251f-effd-4841-b9dc-0242cf182485.jpg','esteira',4/5,1200,.5,.35)
go('gm-3568251f-effd-4841-b9dc-0242cf182485.jpg','esteira-sm',4/5,780,.5,.35)
go('gm-d781c588-f546-44f3-9eb0-6dd98f47aac8.jpg','hack',4/5,960,.5,.6)
go('gm-44eb8b8c-f95c-4d8e-84a2-fc6f00322265.jpg','halteres',4/5,960)
go('gm-9ddb4073-8d55-43a5-9f26-857aba72c370.jpg','peitoral',4/5,800)
go('gm-8ad3f252-7e01-48af-9426-65e5fa41237c.jpg','extensora',4/5,800)
go('gm-bike-lion.png','bicicleta',4/5,661,.6,.5)
go('ig-03.jpg','treino-supino',4/5,480)
go('gm-magda-e-shihan.png','fundadores',524/594,524)
go('ig-02.jpg','treino-passada',4/5,340,.5,.55)
