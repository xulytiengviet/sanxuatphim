"""Original offline artwork for the sample and animatics."""
from PIL import Image, ImageDraw
import math, random

def frame(i):
    r = random.Random(i+20)
    im = Image.new('RGB',(900,1600))
    d = ImageDraw.Draw(im)
    palettes=[('#172733','#ff7743','#ffdaa1'),('#101e38','#448f9a','#f9e5bd'),('#371934','#ec5851','#fcbe77'),('#112434','#6598ae','#ff9662')]
    sky,mid,light=palettes[i%4]
    def blend(a,b,t):
        from PIL.ImageColor import getrgb
        return tuple(round(x+(y-x)*t) for x,y in zip(getrgb(a),getrgb(b)))
    for y in range(1600):
        d.line((0,y,900,y),blend(sky,mid,min(y/710,1)))
    for _ in range(330):
        x,y=r.randrange(900),r.randrange(590)
        d.ellipse((x,y,x+r.choice([1,2,3]),y+2),light)
    x,y=r.randint(310,600),r.randint(450,610)
    R=r.randint(186,264)
    for k in range(R,0,-2):
        d.ellipse((x-k,y-k,x+k,y+k),blend(light,'#fff7ca',1-k/R))
    for _ in range(28):
        a,b=r.randrange(-200,850),r.randrange(510,750)
        d.ellipse((a,b,a+r.randrange(90,400),b+r.randrange(1,8)),blend(mid,light,.29))
    for j in range(6):
        h=710+j*84
        c=blend(mid,'#061923',.25+j*.145)
        phase=r.random()*6
        for a in range(900):
            h+=r.uniform(-4,4)
            b=h+60*math.sin(a/100+phase)-abs(a-450)*.24
            d.line((a,b,a,1600),c)
            if j>=3 and r.random()<.25:
                m=r.randrange(12,68)
                d.polygon([(a-6,b+12),(a,b-m),(a+6,b+12)],c)
    ink='#071015'
    d.polygon([(0,1600),(0,1180),(248,1060),(410,1010),(580,1030),(700,1170),(900,1240),(900,1600)],ink)
    d.ellipse((431,852,468,894),ink)
    d.polygon([(430,887),(469,887),(499,987),(478,982),(477,1030),(460,1030),(449,970),(436,1027),(417,1027),(421,985),(399,990)],ink)
    d.polygon([(428,893),(370,883),(317,899),(368,896),(429,906)],'#fb5628')
    for _ in range(8):
        a,b=r.randrange(150,720),r.randrange(350,640)
        d.line((a-13,b-7,a,b,a+12,b-9),ink,3)
    return im
