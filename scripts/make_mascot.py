"""Generate the original SAVAS waving robot mascot GIF (Pillow required)."""
from pathlib import Path
from PIL import Image, ImageDraw
import math

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'savas-bot.gif'
W,H=170,150
frames=[]
# A fixed palette preserves transparent pixels in each GIF frame.
palette=[
    (1,2,3), (7,22,34), (18,61,78), (34,211,238),
    (94,234,242), (222,251,255), (25,118,145),
    (15,43,60), (123,247,199), (49,164,185),
    (176,246,248), (185,224,237), (92,129,148)
]
flat=[v for rgb in palette for v in rgb]+[0]*(768-len(palette)*3)
for i in range(40):
    t=2*math.pi*i/40
    bob=round(4*math.sin(t))
    frame=Image.new('P',(W,H),0); frame.putpalette(flat)
    d=ImageDraw.Draw(frame)
    def box(x0,y0,x1,y1): return (x0,y0+bob,x1,y1+bob)
    def line(points, fill, width=3): d.line([(x,y+bob) for x,y in points],fill=fill,width=width,joint='curve')
    # Ground shadow and feet.
    d.ellipse((42,133,128,142),fill=7)
    d.rounded_rectangle(box(50,117,80,131),radius=7,fill=2,outline=4,width=2)
    d.rounded_rectangle(box(90,117,120,131),radius=7,fill=2,outline=4,width=2)
    # Left arm and rounded body.
    line([(48,91),(36,103),(43,117)],6,12)
    d.ellipse(box(35,108,48,121),fill=3,outline=1,width=2)
    d.rounded_rectangle(box(48,82,122,123),radius=16,fill=2,outline=4,width=3)
    d.rounded_rectangle(box(66,95,104,113),radius=6,fill=1,outline=9,width=2)
    d.line([(74,104+bob),(80,104+bob),(84,99+bob),(89,108+bob),(94,104+bob),(98,104+bob)],fill=8,width=2)
    # Animated waving forearm.
    a=-0.85+0.55*math.sin(t*2)
    shoulder=(118,94+bob); elbow=(131,85+bob); hand=(round(131+20*math.cos(a)),round(85+20*math.sin(a))+bob)
    d.line([shoulder,elbow,hand],fill=1,width=15,joint='curve')
    d.line([shoulder,elbow,hand],fill=6,width=10,joint='curve')
    d.ellipse((hand[0]-9,hand[1]-9,hand[0]+9,hand[1]+9),fill=3,outline=1,width=3)
    # Hand gesture, two tiny fingers.
    d.line([(hand[0]-3,hand[1]-4),(hand[0]-7,hand[1]-13)],fill=4,width=4)
    d.line([(hand[0]+3,hand[1]-5),(hand[0]+4,hand[1]-15)],fill=4,width=4)
    # Helmet, ear modules and antenna.
    d.rounded_rectangle(box(25,44,43,76),radius=7,fill=2,outline=3,width=3)
    d.rounded_rectangle(box(127,44,145,76),radius=7,fill=2,outline=3,width=3)
    line([(85,30),(85,15)],9,4)
    d.ellipse(box(79,9,91,21),fill=8,outline=1,width=2)
    d.rounded_rectangle(box(35,28,135,93),radius=23,fill=6,outline=1,width=4)
    d.rounded_rectangle(box(39,28,131,87),radius=21,fill=3,outline=4,width=3)
    d.rounded_rectangle(box(47,39,123,78),radius=14,fill=1,outline=2,width=2)
    # Blinking eyes and a small happy mouth.
    if i in (18,19,20):
        line([(59,57),(70,57)],4,4); line([(100,57),(111,57)],4,4)
    else:
        d.rounded_rectangle(box(59,48,70,64),radius=5,fill=4)
        d.rounded_rectangle(box(100,48,111,64),radius=5,fill=4)
    d.arc(box(78,57,92,69),0,180,fill=10,width=3)
    # Panel details and soft visual accents.
    d.rounded_rectangle(box(57,32,82,35),radius=1,fill=5)
    d.ellipse(box(109,81,114,86),fill=8)
    if i%10<5: d.ellipse(box(116,81,121,86),fill=8)
    else: d.ellipse(box(116,81,121,86),fill=9)
    frames.append(frame)
frames[0].save(OUT,save_all=True,append_images=frames[1:],duration=75,loop=0,
               transparency=0,disposal=2,optimize=False)
print(f'Generated {OUT}: {len(frames)} frames')
