from PIL import Image, ImageDraw, ImageFilter, ImageFont
import struct, random, io
S=2048
random.seed(7)
def mk():
    im=Image.new("RGBA",(S,S),(0,0,0,0))
    m=Image.new("L",(S,S),0); ImageDraw.Draw(m).rounded_rectangle((100,100,S-100,S-100),440,fill=255)
    bg=Image.new("RGBA",(S,S))
    px=ImageDraw.Draw(bg)
    for y in range(S):
        t=y/S; px.line((0,y,S,y),fill=(int(6+10*t),int(14+24*t),int(30+40*t),255))
    # block grid
    g=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(g)
    n=8; cell=(S-440)/n
    for i in range(n):
        for j in range(n):
            x=220+i*cell; y=220+j*cell
            a=random.choice([30,45,70,110,160,230]); 
            col=(0,229,255,a) if random.random()>.25 else (80,255,170,a)
            d.rounded_rectangle((x+12,y+12,x+cell-12,y+cell-12),26,fill=col)
    bg=Image.alpha_composite(bg,g)
    # dark center plate for N
    pl=Image.new("RGBA",(S,S),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((520,520,S-520,S-520),150,fill=(5,12,24,235),outline=(0,229,255,255),width=14)
    glow=pl.filter(ImageFilter.GaussianBlur(40)); bg=Image.alpha_composite(bg,glow); bg=Image.alpha_composite(bg,pl)
    # N glyph as polyline
    nl=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(nl)
    pts=[(740,1320),(740,730),(1308,1320),(1308,730)]
    d.line(pts,fill=(0,240,255,255),width=96,joint="curve")
    for p in pts: d.ellipse((p[0]-48,p[1]-48,p[0]+48,p[1]+48),fill=(0,240,255,255))
    gl=nl.filter(ImageFilter.GaussianBlur(36)); bg=Image.alpha_composite(bg,gl); bg=Image.alpha_composite(bg,nl)
    # prompt cursor
    d=ImageDraw.Draw(bg)
    d.rounded_rectangle((740,1420,980,1470),12,fill=(80,255,170,255))
    d.rounded_rectangle((1060,1420,1308,1470),12,fill=(80,255,170,120))
    bg.putalpha(m)
    # border
    ImageDraw.Draw(bg).rounded_rectangle((100,100,S-100,S-100),440,outline=(0,229,255,200),width=10)
    bg.putalpha(m)
    return bg
im=mk(); im.save("icon2048.png")
sizes={"ic07":128,"ic08":256,"ic09":512,"ic10":1024,"ic11":32,"ic12":64,"ic13":256,"ic14":512}
data=b""
for k,s in sizes.items():
    b=io.BytesIO(); im.resize((s,s),Image.LANCZOS).save(b,"PNG"); b=b.getvalue()
    data+=k.encode()+struct.pack(">I",len(b)+8)+b
open("AppIcon.icns","wb").write(b"icns"+struct.pack(">I",len(data)+8)+data)
im.resize((512,512),Image.LANCZOS).save("NexusIcon_preview.png")
