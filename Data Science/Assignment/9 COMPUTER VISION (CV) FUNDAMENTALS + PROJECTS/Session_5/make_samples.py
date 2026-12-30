from skimage import data
import cv2
import numpy as np
face=cv2.cvtColor(data.astronaut(),cv2.COLOR_RGB2BGR)
for i in range(10):
    cv2.imwrite(f'cam_{i:02}.jpg',np.roll(face,i*2,axis=1))
w=cv2.VideoWriter('door_clip.mp4',cv2.VideoWriter_fourcc(*'mp4v'),15,(640,480))
assert w.isOpened()
for i in range(150):
    frame=np.full((480,640,3),180,np.uint8)
    cv2.rectangle(frame,(220,50),(420,440),(80,90,100),-1)
    if 20<=i<130:
        x=int((i-20)*440/110)
        frame[100:300,x:x+200]=cv2.resize(face,(200,200))
    w.write(frame)
w.release()
