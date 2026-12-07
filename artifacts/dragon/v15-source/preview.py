from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import scene
P=Path(__file__).parent; font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
frames=[]
for t in [0,2.7,4.3,7.2,11.3,12.28,14.0]:
 im,_=scene.render(t);im.save(P/f'frame_{t}.png');frames.append(im)
sheet=Image.new('RGB',(960,270*4),(17,19,24))
for k,im in enumerate(frames):sheet.paste(im,(k%2*480,k//2*270))
d=ImageDraw.Draw(sheet);d.text((500,840),'V15 / Actual V14 geometry',font=font,fill='white');d.text((500,870),'Membrane constraints + landing response',font=font,fill='white');sheet.save(P/'storyboard.png')
ims=[]
for t in np.linspace(11.85,13.05,19):
 im,_=scene.render(float(t));ims.append(im)
ims[0].save(P/'landing_preview.gif',save_all=True,append_images=ims[1:],duration=67,loop=0)
