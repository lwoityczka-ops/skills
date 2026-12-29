"""Original, silent, vertical illustration renderer. No external assets, music or services."""
import math
import os
import shutil
import subprocess
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 720, 1280, 24
BG = "#f5f1e7"
INK = "#172f32"
TEAL = "#157c79"
GOLD = "#ffc565"
TERR = "#bf593a"
MUTED = "#9cafaa"

@lru_cache(maxsize=24)
def font(size, bold=False):
    candidates = [
        os.environ.get("STUDIO_FONT_BOLD" if bold else "STUDIO_FONT_REGULAR"),
        "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in filter(None, candidates):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass
    raise RuntimeError("Set STUDIO_FONT_BOLD and STUDIO_FONT_REGULAR to local authorized TrueType fonts.")

def rounded_line(d, points, fill, width):
    p=[(round(x),round(y)) for x,y in points]
    d.line(p,fill=fill,width=width,joint="curve")
    r=width/2
    for x,y in p:
        d.ellipse((x-r,y-r,x+r,y+r),fill=fill)

def text_fit(d, text, y, max_width=570, max_size=58, max_lines=3, color=INK):
    # Word-wrap, and reject rather than clip a pathological token.
    for size in range(max_size,24,-2):
        f=font(size,True); lines=[]; line=""
        for word in text.split():
            trial=(line+" "+word).strip()
            if d.textlength(trial,font=f)<=max_width:
                line=trial
            else:
                if line: lines.append(line)
                line=word
        if line: lines.append(line)
        if len(lines)<=max_lines and all(d.textlength(l,font=f)<=max_width for l in lines):
            for i,l in enumerate(lines):
                d.text((W/2,y+i*(size+12)),l,font=f,fill=color,anchor="mt")
            return
    raise ValueError("Caption does not fit mobile title safe area.")

def stick(d,x,y,action,u):
    bob=4*math.sin(u*math.tau)
    y+=bob
    head=(x,y-122); r=37
    d.ellipse((x-74,y+174,x+74,y+193),fill="#d9dfd6")
    d.ellipse((head[0]-r,head[1]-r,head[0]+r,head[1]+r),fill=BG,outline=INK,width=9)
    d.ellipse((x-13,head[1]-3,x-8,head[1]+3),fill=INK)
    d.ellipse((x+9,head[1]-3,x+14,head[1]+3),fill=INK)
    d.arc((x-10,head[1]+4,x+12,head[1]+21),0,180,fill=INK,width=3)
    rounded_line(d,[(x,y-84),(x,y+51)],INK,11)
    sway=10*math.sin(u*math.tau)
    if action=="dilemma":
        arms=[[(x,y-42),(x-57,y-19),(x-72,y-58)],[(x,y-42),(x+55,y-21),(x+72,y-62)]]
    elif action=="try":
        arms=[[(x,y-42),(x-50,y+5),(x-61,y+40)],[(x,y-42),(x+58,y-24),(x+85,y-57+sway)]]
    elif action=="reflect":
        arms=[[(x,y-42),(x-55,y-2),(x-34,y+17)],[(x,y-42),(x+52,y-3),(x+26,y-91)]]
    else:
        arms=[[(x,y-42),(x-65,y-46),(x-78,y-75+sway)],[(x,y-42),(x+64,y-65),(x+88,y-102+sway)]]
    for arm in arms: rounded_line(d,arm,INK,10)
    step=16*math.sin(u*math.tau) if action=="resolve" else 0
    rounded_line(d,[(x,y+51),(x-40,y+115),(x-54-step,y+172)],INK,11)
    rounded_line(d,[(x,y+51),(x+36,y+119),(x+47+step,y+173)],INK,11)
    # Character's own graphic scarf - one consistent identity.
    rounded_line(d,[(x-22,y-79),(x+25,y-77),(x+44,y-55+sway)],TERR,12)

def block(d,x,y,action,u):
    bob=4*math.sin(u*math.tau); y+=bob
    d.ellipse((x-110,y+178,x+110,y+205),fill="#c7d8d3")
    def cube(cx,cy,w,h,front,side,top):
        depth=max(10,w*.20); left=cx-w/2; right=cx+w/2
        d.polygon([(left,cy),(left+depth,cy-depth),(right+depth,cy-depth),(right,cy)],fill=top)
        d.polygon([(right,cy),(right+depth,cy-depth),(right+depth,cy+h-depth),(right,cy+h)],fill=side)
        d.rectangle((left,cy,right,cy+h),fill=front)
    # Distinct angled non-game figure, with rounded features.
    cube(x-23,y+65,37,105,"#286a70","#16464d","#639c99")
    cube(x+23,y+65,37,105,"#286a70","#16464d","#639c99")
    cube(x,y-40,93,113,"#4f9b94","#246b70","#8dc3b3")
    swing=10*math.sin(u*math.tau)
    hand_y=y-46 if action in ("try","resolve") else y+20
    d.line((x-47,y-22,x-79,y+38),fill="#26686e",width=27)
    d.line((x+49,y-18,x+90,hand_y+swing),fill="#26686e",width=27)
    d.ellipse((x-91,y+25,x-65,y+51),fill=GOLD)
    d.ellipse((x+76,hand_y+swing-13,x+102,hand_y+swing+13),fill=GOLD)
    cube(x,y-143,88,91,GOLD,"#d79447","#ffe49a")
    d.ellipse((x-24,y-112,x-14,y-102),fill=INK)
    d.ellipse((x+12,y-112,x+22,y-102),fill=INK)
    d.arc((x-14,y-104,x+15,y-80),0,180,fill=INK,width=4)
    d.rounded_rectangle((x-25,y-45,x+30,y-32),radius=5,fill=TERR)

def icon(d,action,x,y,u):
    r=63
    d.rounded_rectangle((x-r,y-r,x+r,y+r),radius=24,fill="#ffffff",outline="#d6e4dd",width=3)
    if action=="dilemma":
        # Draw a question mark from geometry rather than reliance on special glyphs.
        d.arc((x-22,y-34,x+22,y+10),200,480,fill=TEAL,width=10)
        rounded_line(d,[(x+9,y+3),(x,y+19)],TEAL,8)
        d.ellipse((x-5,y+30,x+5,y+40),fill=TEAL)
    elif action=="try":
        d.rounded_rectangle((x-31,y-30,x+33,y+32),radius=9,fill=GOLD)
        rounded_line(d,[(x-13,y+4),(x-2,y+15),(x+19,y-12)],INK,6)
    elif action=="reflect":
        d.ellipse((x-29,y-31,x+20,y+18),outline=TEAL,width=8)
        rounded_line(d,[(x+17,y+14),(x+34,y+34)],TEAL,8)
    else:
        rounded_line(d,[(x-30,y+25),(x-30,y+4),(x-2,y+4),(x-2,y-17),(x+24,y-17),(x+24,y-34)],TEAL,9)
        rounded_line(d,[(x+11,y-23),(x+24,y-36),(x+36,y-23)],TEAL,7)

def frame(scene,style,u,index,n,label="ORIGINAL SHORT"):
    im=Image.new("RGB",(W,H),BG if style=="stick" else "#e5f1ec")
    d=ImageDraw.Draw(im)
    # Quiet upper/lower safe zones, large message and one visual focal point.
    d.rounded_rectangle((68,106,652,131),radius=12,fill="#d8ded7")
    d.rounded_rectangle((68,106,68+584*(index+u)/n,131),radius=12,fill=TEAL)
    d.text((360,181),label.upper(),font=font(25,True),fill=TEAL,anchor="mt")
    text_fit(d,scene["text"],245)
    # A large colored stage, gentle visual motion and consistent props.
    d.rounded_rectangle((70,515,650,1015),radius=48,fill="#dcebe3" if style=="stick" else "#b8d6d0")
    if style=="block":
        d.polygon([(70,918),(255,848),(650,905),(650,1010),(70,1010)],fill="#beded4")
    else:
        d.line((110,944,610,944),fill="#c7d8cf",width=3)
    x=305+20*math.sin(u*math.pi) if scene["action"]=="resolve" else 305
    (stick if style=="stick" else block)(d,x,755,scene["action"],u)
    icon(d,scene["action"],520,655+7*math.sin(u*math.tau),u)
    d.text((360,1070),f"STEP {index+1} OF {n}",font=font(23,True),fill=TEAL,anchor="mt")
    return im

def render(scenes,style,out,label="ORIGINAL SHORT"):
    if style not in ("stick","block"):
        raise ValueError("Unknown original visual style")
    if not shutil.which("ffmpeg"):
        raise RuntimeError("FFmpeg not found")
    out=Path(out)
    if out.exists():
        raise FileExistsError(out)
    tmp=out.with_name(out.stem+".partial.mp4")
    if tmp.exists(): raise FileExistsError(tmp)
    p=subprocess.Popen(["ffmpeg","-hide_banner","-loglevel","error","-n","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-preset","fast","-crf","20","-pix_fmt","yuv420p","-movflags","+faststart",str(tmp)],stdin=subprocess.PIPE)
    try:
        for index,scene in enumerate(scenes):
            count=round(scene["seconds"]*FPS)
            for f in range(count):
                p.stdin.write(frame(scene,style,f/max(1,count-1),index,len(scenes),label).tobytes())
        p.stdin.close()
        if p.wait()!=0: raise RuntimeError("FFmpeg encoding failed")
        tmp.rename(out)
    except BaseException:
        if p.poll() is None:
            p.kill()
        p.wait()
        tmp.unlink(missing_ok=True)
        raise
