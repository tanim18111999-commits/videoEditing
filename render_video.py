from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, subprocess, imageio_ffmpeg, os, math
W,H,FPS=720,1280,24
AUDIO='(Audio) WhatsApp Video 2026-12-10 at 12.09.43 AM.m4a'
OUT='output/final-advertisement.mp4'
DUR=75.77
font_path='assets/bn.ttf'
B=lambda s: ImageFont.truetype(font_path,s)
LAT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
L=lambda s: ImageFont.truetype(LAT,s)
BLUE=(51,111,242); CYAN=(67,208,222); NAVY=(14,35,65); MUTED=(96,116,139)
scenes=[
(0,7,['SSC / দাখিল','২৭ ব্যাচ','গণিত নিয়ে ভয়?'],'আপনাদের জন্য বিশেষ বার্তা'),
(7,16,['প্রতি বছর','অনেক শিক্ষার্থী','গণিতে ফেল করে'],'এই ভয় কাটানোর সময় এখনই'),
(16,25,['পরীক্ষা','সামনেই!'],'প্রস্তুতি শুরু হোক সঠিকভাবে'),
(25,33,['দুর্বলতা কাটানোর','বিশাল সুযোগ'],'তোমাদের জন্য'),
(33,43,['FREE','WhatsApp','Support Group'],'গণিত প্রস্তুতিতে পাশে থাকব'),
(43,55,['Special Suggestion','সঠিক দিকনির্দেশনা','পূর্ণাঙ্গ Guideline'],'সবকিছুই একদম FREE'),
(55,68,['কমেন্ট বক্সে','পেয়ে যাবে','Join Link'],'এখনই যুক্ত হয়ে যাও'),
(68,75.77,['বন্ধুদেরও','যুক্ত করে দাও'],'গণিতের ভয় আর নয়!')]
# background source photo prepared lazily
photo=Image.open('WhatsApp Image 2026-11-13 at 7.59.07 PM.jpeg').convert('RGB')
# crop portrait to lower photo window
pw,ph=photo.size; ratio=650/610
if pw/ph>ratio:
 nw=int(ph*ratio); photo=photo.crop(((pw-nw)//2,0,(pw+nw)//2,ph))
else:
 nh=int(pw/ratio); photo=photo.crop((0,(ph-nh)//2,pw,(ph+nh)//2))
photo=photo.resize((650,610),Image.Resampling.LANCZOS)
photo=photo.filter(ImageFilter.GaussianBlur(0.15))

def centered(draw,text,y,font,fill,stroke=0):
 box=draw.textbbox((0,0),text,font=font,stroke_width=stroke)
 draw.text(((W-(box[2]-box[0]))/2,y),text,font=font,fill=fill,anchor=None,stroke_width=stroke,stroke_fill=(255,255,255))

def render(t):
 i=next((j for j,s in enumerate(scenes) if s[0]<=t<s[1]),len(scenes)-1); st,en,lines,sub=scenes[i]; p=(t-st)/(en-st); fade=min(1,p*5,(1-p)*5)
 im=Image.new('RGB',(W,H),(246,249,248)); d=ImageDraw.Draw(im,'RGBA')
 # subtle paper grid and fine technical marks
 for x in range(38,W,100):
  for y in range(36,H,100):
   d.ellipse((x-1,y-1,x+1,y+1),fill=(116,145,156,28))
   d.line((x-4,y,x+4,y),fill=(116,145,156,24),width=1); d.line((x,y-4,x,y+4),fill=(116,145,156,24),width=1)
 # soft accent geometry
 d.ellipse((520+int(7*math.sin(t)),75,810+int(7*math.sin(t)),365),fill=(70,214,225,25))
 d.rounded_rectangle((44,48,676,56),radius=4,fill=(51,111,242,35))
 d.rounded_rectangle((44,48,44+int(632*(t/DUR)),56),radius=4,fill=(*BLUE,220))
 # series label
 centered(d,'SSC  •  DAKHIL 2027',83,L(18),MUTED)
 # headline group
 sizes=[58,72,48] if len(lines)>2 else [55,65,60]
 total=0
 for line in lines: total+= 92 if any(ord(c)>255 for c in line) else 84
 y=180+(380-total)//2
 for k,line in enumerate(lines):
  bn=any(ord(c)>255 for c in line); font=B(sizes[min(k,len(sizes)-1)]) if bn else L(sizes[min(k,len(sizes)-1)])
  col=BLUE if k==len(lines)-1 and i in (0,3,7) else (NAVY if k%2==0 else BLUE)
  # light card behind the callout keywords
  if (i==4 and k==0) or (i==7 and k==1):
   d.rounded_rectangle((75,y-8,645,y+82),radius=23,fill=(*BLUE,240)); col=(255,255,255)
  centered(d,line,y,font,col,stroke=1); y+=92 if bn else 84
 # Caption ribbon
 d.rounded_rectangle((55,548,665,611),radius=15,fill=(*BLUE,242))
 centered(d,sub,562,B(24) if any(ord(c)>255 for c in sub) else L(21),(255,255,255))
 # Image window, framing follows reference's presenter-led lower half
 top=640
 # slight color border
 d.rounded_rectangle((23,top-5,697,H+15),radius=27,fill=(*CYAN,180))
 im.paste(photo,(35,top))
 # bottom photo shadow veil
 overlay=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(overlay)
 od.rectangle((35,top+515,685,H),fill=(9,25,48,160)); im=Image.alpha_composite(im.convert('RGBA'),overlay)
 d=ImageDraw.Draw(im,'RGBA')
 d.rounded_rectangle((58,1100,662,1216),radius=23,fill=(255,255,255,238))
 centered(d,'FREE WHATSAPP SUPPORT GROUP',1121,L(22),NAVY)
 centered(d,'বিশেষ সহায়তা • একদম ফ্রি',1160,B(24),BLUE)
 # recurring decorative math glyphs
 for j,(x,y,txt) in enumerate([(39,410,'＋'),(636,407,'÷'),(644,630,'×')]):
  centered_at=(x,y)
  d.text(centered_at,txt,font=L(28),fill=(*CYAN,130),anchor='mm')
 # fade endpoints without flash
 if fade<1:
  veil=Image.new('RGBA',(W,H),(246,249,248,int((1-fade)*255))); im=Image.alpha_composite(im,veil)
 return im.convert('RGB')

os.makedirs('output',exist_ok=True)
ff=imageio_ffmpeg.get_ffmpeg_exe()
cmd=[ff,'-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',AUDIO,'-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t',str(DUR),'-movflags','+faststart',OUT]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for frame in range(round(DUR*FPS)):
 p.stdin.write(np.asarray(render(frame/FPS),dtype=np.uint8).tobytes())
p.stdin.close(); rc=p.wait()
if rc: raise SystemExit(rc)
print('Rendered',OUT)
