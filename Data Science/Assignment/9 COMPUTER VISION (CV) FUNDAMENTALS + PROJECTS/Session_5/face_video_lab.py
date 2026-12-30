# Task 2: webcam capture (enable for actual submission)
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import time
from pathlib import Path
CAPTURE_WEBCAM = False
if CAPTURE_WEBCAM:
    cap=cv2.VideoCapture(0)
    try:
        if not cap.isOpened(): raise RuntimeError('Webcam unavailable')
        for _ in range(5):
            ret,_=cap.read()
            if not ret: raise RuntimeError('Warmup failed')
        for i in range(10):
            ret,frame=cap.read()
            if not ret: raise RuntimeError('Capture failed')
            cv2.imwrite(f'cam_{i:02}.jpg',frame)
            time.sleep(0.5)
    finally: cap.release()
def load(path):
    img=cv2.imread(str(path))
    if img is None: raise FileNotFoundError(path)
    return img
frames=[load(f'cam_{i:02}.jpg') for i in range(10)]
def grid(frames,path):
    fig,axes=plt.subplots(2,5,figsize=(15,6))
    for i,(ax,img) in enumerate(zip(axes.flat,frames)):
        ax.imshow(cv2.cvtColor(img,cv2.COLOR_BGR2RGB)); ax.set_title(f'Frame {i:02}'); ax.axis('off')
    fig.tight_layout(); fig.savefig(path); plt.show(); plt.close(fig)
grid(frames,'webcam_grid.png')
# Task 3: Haar face detection
cascade=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
assert not cascade.empty()
def mark(img):
    img=img.copy()
    faces=cascade.detectMultiScale(cv2.cvtColor(img,cv2.COLOR_BGR2GRAY),scaleFactor=1.1,minNeighbors=5,minSize=(60,60))
    for x,y,w,h in faces: cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
    return img,len(faces)
marked=[]
for i,img in enumerate(frames):
    result,n=mark(img); marked.append(result); print(f'Frame {i:02}: {n} faces')
grid(marked,'faces_marked_grid.png')
# Task 4: motion detection
cap=cv2.VideoCapture('door_clip.mp4')
assert cap.isOpened()
rows=[]; prev=None; fps=cap.get(cv2.CAP_PROP_FPS)
assert fps>0
try:
    while True:
        ret,img=cap.read()
        if not ret: break
        img=cv2.resize(img,(480,round(img.shape[0]*480/img.shape[1])))
        gray=cv2.GaussianBlur(cv2.cvtColor(img,cv2.COLOR_BGR2GRAY),(5,5),0)
        count=0 if prev is None else int(np.count_nonzero(cv2.threshold(cv2.absdiff(gray,prev),25,255,cv2.THRESH_BINARY)[1]))
        rows.append(dict(frame_no=len(rows),motion_pixels=count,motion=count/gray.size>0.02)); prev=gray
finally: cap.release()
assert rows
log=pd.DataFrame(rows); log.to_csv('motion_log.csv',index=False)
print('Motion frames:',int(log.motion.sum()))
# Task 1: annotated video
cap=cv2.VideoCapture('door_clip.mp4'); writer=None; n=0
try:
    while True:
        ret,img=cap.read()
        if not ret: break
        img=cv2.resize(img,(480,round(img.shape[0]*480/img.shape[1])))
        if writer is None:
            writer=cv2.VideoWriter('door_clip_annotated.mp4',cv2.VideoWriter_fourcc(*'mp4v'),fps,(img.shape[1],img.shape[0])); assert writer.isOpened()
        img,_=mark(img)
        cv2.putText(img,f'Frame {n}',(10,25),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,255,0),2)
        if log.iloc[n].motion: cv2.putText(img,'MOTION',(10,55),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,255),2)
        writer.write(img); n+=1
finally:
    cap.release()
    if writer is not None: writer.release()
check=cv2.VideoCapture('door_clip_annotated.mp4'); out=0
try:
    while check.read()[0]: out+=1
finally: check.release()
assert out==n==len(log)
print('Input and output frame counts:',n,out)
