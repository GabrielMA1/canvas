#!/usr/bin/env python3
"""Render original, silent motion-design samples (Pillow, fontTools, Brotli, ffmpeg).

Run from any directory: python3 tools/render-samples.py
These are studio/concept samples, never client work or performance evidence.
Font: the site's self-hosted Archivo, licensed under SIL OFL 1.1.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import math
import subprocess

from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'videos'
W, H, FPS, DURATION = 720, 1280, 24, 12
CREAM = '#F3EFE5'
BLUE = '#193BCB'
INK = '#181C25'


def ease(t):
    t = max(0, min(1, t))
    return 1 - (1 - t) ** 3


with TemporaryDirectory(prefix='rielart-sample-fonts-') as work:
    for weight, width, name in [(760, 82, 'display'), (650, 100, 'medium'), (430, 100, 'body')]:
        source = TTFont(ROOT / 'assets/fonts/archivo-latin-var.woff2')
        coords = {a.axisTag: (weight if a.axisTag == 'wght' else width if a.axisTag == 'wdth' else a.defaultValue) for a in source['fvar'].axes}
        font = instantiateVariableFont(source, coords, inplace=True)
        font.flavor = None
        font.save(Path(work) / f'{name}.ttf')

    cache = {}

    def font(size, style='display'):
        key = (size, style)
        if key not in cache:
            cache[key] = ImageFont.truetype(str(Path(work) / f'{style}.ttf'), size)
        return cache[key]

    def text(d, xy, value, size, fill, style='display', spacing=1.04):
        x, y = xy
        for line in value.split('\n'):
            d.text((x, y), line, font=font(size, style), fill=fill)
            y += size * spacing

    def pill(d, box, value, bg, fg, size=24):
        d.rounded_rectangle(box, radius=(box[3]-box[1])/2, fill=bg)
        f = font(size, 'medium')
        width = d.textlength(value, font=f)
        d.text(((box[0]+box[2]-width)/2, box[1]+(box[3]-box[1]-size)/2-2), value, font=f, fill=fg)

    def arrow(d, x, y, color, scale=1):
        d.line((x, y, x+60*scale, y), fill=color, width=5)
        d.line((x+43*scale,y-17*scale,x+60*scale,y,x+43*scale,y+17*scale),fill=color,width=5)

    def star(d, cx, cy, r, color):
        points=[]
        for i in range(8):
            a=math.pi*i/4
            radius=r if i%2==0 else r*.21
            points.append((cx+math.cos(a)*radius,cy+math.sin(a)*radius))
        d.polygon(points,fill=color)

    def footer(d, t, color, label):
        d.line((46,1164,674,1164),fill=color,width=1)
        text(d,(46,1182),label,19,color,'medium')
        text(d,(46,1215),'Original motion design by RielArt · Sound-off sample',17,color,'body')
        d.rectangle((46,1254,674,1257),fill=color)
        d.rectangle((46,1251,46+628*t/DURATION,1260),fill=color)

    def website_card(d, y, t):
        d.rounded_rectangle((46,y,674,y+530),radius=16,fill=CREAM)
        d.line((46,y+56,674,y+56),fill='#D9D5CA',width=2)
        for x in (70,88,106):d.ellipse((x,y+23,x+8,y+31),fill='#C2C0B7')
        text(d,(140,y+14),'a clearer first impression',21,INK,'body')
        text(d,(79,y+83),'RielArt',26,INK,'medium')
        text(d,(79,y+152),'YOUR BUSINESS.\nLOOKING ITS BEST.',56,BLUE)
        text(d,(79,y+292),'A clear offer. A useful website.\nAn easy next step.',24,INK,'body',1.5)
        pill(d,(79,y+389,344,y+445),'Let’s get started',BLUE,CREAM,23)
        arrow(d,548,y+419,BLUE)
        # The reveal is a design animation, never a fictional results dashboard.
        progress=ease((t-.5)/1.5)
        d.rectangle((79,y+487,79+560*progress,y+494),fill=BLUE)

    def rielart(scene, u, t):
        im=Image.new('RGB',(W,H),BLUE if scene!=1 else CREAM)
        d=ImageDraw.Draw(im)
        fg=CREAM if scene!=1 else BLUE
        text(d,(46,44),'RielArt',36,fg,'medium')
        text(d,(46,104),'BRAND / WEB / MOTION',20,fg,'medium')
        off=60*(1-ease(u/.65))
        if scene==0:
            text(d,(46,222+off),'LOOK\nTHE PART.',112,CREAM)
            text(d,(46,491+off),'GET FOUND.',88,CREAM)
            text(d,(46,627),'A website that makes\nyour business easy to understand.',29,CREAM,'body',1.45)
            # Modular identity tiles move into a confident, simple composition.
            y=815+40*(1-ease(u/1.1))
            for i,label in enumerate(['BRAND','WEB','ADS']):
                x=46+i*216
                d.rectangle((x,y,x+196,y+178),fill=CREAM)
                if i==0:
                    d.ellipse((x+48,y+23,x+148,y+123),fill=BLUE)
                    d.rectangle((x+98,y+23,x+148,y+73),fill=CREAM)
                elif i==1:
                    d.rectangle((x+31,y+30,x+165,y+117),outline=BLUE,width=4)
                    d.line((x+31,y+53,x+165,y+53),fill=BLUE,width=4)
                    d.rectangle((x+44,y+68,x+111,y+104),fill=BLUE)
                else:star(d,x+98,y+77,53,BLUE)
                text(d,(x+23,y+139),label,21,BLUE,'medium')
        elif scene==1:
            text(d,(46,196+off),'ONE CLEAR\nWEBSITE.',92,BLUE)
            website_card(d,460+off,u)
            text(d,(46,1062),'Four pages. One connected identity.',25,INK,'medium')
        else:
            text(d,(46,210+off),'YOUR NEXT\nCHAPTER.',96,CREAM)
            text(d,(46,488),'Brand & Website Launch',30,CREAM,'medium')
            text(d,(46,559),'$349',155,CREAM)
            text(d,(51,743),'USD one time · up to four pages',26,CREAM,'body')
            pill(d,(46,848,674,943),'Explore rielart.com',CREAM,BLUE,35)
            text(d,(46,985),'Your website. Your accounts.\nA clear scope from the start.',28,CREAM,'body',1.5)
        footer(d,t,fg,'STUDIO SAMPLE · RIELART')
        return im

    def window(d,x,y,width,height,u):
        d.rounded_rectangle((x,y,x+width,y+height),radius=15,fill='#BBD4C6')
        # A wipe of fresh light crosses the stylized window.
        wipe=int(width*ease((u-.3)/1.9))
        d.rounded_rectangle((x,y,x+wipe,y+height),radius=15,fill='#EAF4E4')
        d.line((x+width/2,y,x+width/2,y+height),fill='#164D3B',width=13)
        d.line((x,y+height/2,x+width,y+height/2),fill='#164D3B',width=13)
        d.rounded_rectangle((x,y,x+width,y+height),radius=15,outline='#164D3B',width=13)
        for dx,dy,r in [(width*.26,height*.3,32),(width*.74,height*.73,43)]:
            star(d,x+dx,y+dy,r*(.7+.3*math.sin(u*2)**2),'#164D3B')

    def cleaning(scene,u,t):
        cream='#F1F3DF';green='#164D3B';mint='#CADFBC'
        im=Image.new('RGB',(W,H),cream if scene!=2 else green)
        d=ImageDraw.Draw(im);fg=green if scene!=2 else cream
        star(d,72,77,25,fg)
        text(d,(113,48),'CLEAR DAY',31,fg,'medium')
        text(d,(46,119),'HOME CLEANING · BRAND CONCEPT',18,fg,'medium')
        off=55*(1-ease(u/.65))
        if scene==0:
            text(d,(46,218+off),'A FRESH\nSTART.',116,green)
            text(d,(46,491),'Less on your to-do list.\nMore room to enjoy home.',30,green,'body',1.45)
            window(d,115,657,490,385,u)
        elif scene==1:
            text(d,(46,218+off),'MAKE ROOM\nFOR YOUR\nWEEKEND.',91,green)
            labels=['Routine clean','Deep clean','Move-in clean']
            for i,label in enumerate(labels):
                y=643+i*126+45*(1-ease((u-i*.18)/.7))
                d.rounded_rectangle((46,y,674,y+101),radius=10,fill=mint)
                d.ellipse((72,y+29,113,y+70),fill=green)
                d.line((82,y+48,91,y+58,104,y+40),fill=cream,width=4)
                text(d,(141,y+27),label,33,green,'medium')
        else:
            text(d,(46,224+off),'COME HOME\nTO A CLEAN\nSLATE.',97,cream)
            star(d,570,720,75,cream)
            text(d,(46,715),'A little more calm.\nA little less mess.',30,cream,'body',1.5)
            pill(d,(46,920,674,1016),'Request a clean',cream,green,35)
            text(d,(46,1065),'CLEAR DAY · HOME CLEANING',23,cream,'medium')
        footer(d,t,fg,'CONCEPT SAMPLE · FICTIONAL CLEANING BRAND')
        return im

    def painting(scene,u,t):
        cream='#F5E9DA';terra='#A8432C';ink='#42291F';sand='#D7B89B'
        im=Image.new('RGB',(W,H),cream if scene!=2 else terra)
        d=ImageDraw.Draw(im);fg=ink if scene!=2 else cream
        text(d,(46,44),'FORM & FIELD',33,fg,'medium')
        text(d,(46,108),'INTERIOR PAINTING · BRAND CONCEPT',18,fg,'medium')
        off=55*(1-ease(u/.65))
        if scene==0:
            text(d,(46,213+off),'NEW COLOUR.\nNEW FEELING.',92,ink)
            # Original painted-wall illustration with a moving roller.
            d.rectangle((46,502,674,1033),fill=sand)
            end=502+531*ease((u-.25)/2.2)
            d.rectangle((46,502,674,end),fill=terra)
            roller_y=min(840,end)
            d.rounded_rectangle((148,roller_y-32,554,roller_y+17),radius=12,fill=cream)
            d.line((554,roller_y-4,589,roller_y-4,589,roller_y+64,354,roller_y+64,354,roller_y+131),fill=ink,width=9)
            d.rounded_rectangle((337,roller_y+116,371,roller_y+187),radius=10,fill=ink)
            text(d,(46,1077),'A new chapter for a familiar room.',25,ink,'body')
        elif scene==1:
            text(d,(46,213+off),'THE SAME\nSPACE.\nA NEW MOOD.',93,ink)
            # Architectural illustration: a warm wall, arch, side table and plant.
            y=640
            d.rectangle((46,y,674,1107),fill=terra)
            d.rounded_rectangle((121,y+38,393,1130),radius=136,fill=cream)
            d.rectangle((121,y+172,393,1107),fill=cream)
            d.polygon([(46,1060),(674,1060),(674,1107),(46,1107)],fill=sand)
            d.ellipse((188,947,449,995),fill=ink)
            d.rectangle((232,977,251,1107),fill=ink)
            d.rectangle((389,977,408,1107),fill=ink)
            d.polygon([(522,994),(600,994),(585,1107),(539,1107)],fill=cream)
            sway=7*math.sin(u*1.2)
            d.line((560,1000,551+sway,783),fill=ink,width=7)
            for xx,yy in [(498,837),(548,802),(508,897),(555,875)]:
                d.ellipse((xx+sway,yy,xx+65+sway,yy+34),fill=ink)
        else:
            text(d,(46,215+off),'LOVE YOUR\nSPACE\nAGAIN.',114,cream)
            text(d,(46,659),'Thoughtful colour.\nA considered finish.',32,cream,'body',1.5)
            for i,color in enumerate([cream,sand,'#C57753']):
                x=46+121*i
                d.ellipse((x,806,x+91,897),fill=color)
            pill(d,(46,958,674,1054),'Plan your refresh',cream,terra,35)
        footer(d,t,fg,'CONCEPT SAMPLE · FICTIONAL PAINTING BRAND')
        return im

    OUT.mkdir(exist_ok=True)
    for number,renderer in enumerate([rielart,cleaning,painting],1):
        target=OUT/f'rielart-ad-{number:02d}.mp4'
        command=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}',
                 '-framerate',str(FPS),'-i','pipe:0','-an','-c:v','libx264','-preset','slow','-crf','24',
                 '-pix_fmt','yuv420p','-profile:v','high','-level','3.1','-movflags','+faststart','-threads','2',str(target)]
        process=subprocess.Popen(command,stdin=subprocess.PIPE)
        for frame in range(FPS*DURATION):
            t=frame/FPS;scene=min(2,int(t//4));u=t-scene*4
            im=renderer(scene,u,t)
            process.stdin.write(im.tobytes())
        process.stdin.close()
        if process.wait():raise RuntimeError(f'Encoding failed: {target}')
        renderer(0,2,2).save(OUT/f'rielart-ad-{number:02d}-poster.jpg',quality=88,optimize=True)
        print(f'{target.name}: {target.stat().st_size:,} bytes',flush=True)
