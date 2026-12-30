import cv2
import numpy as np
# Synthetic college entrance illustration, not a real photograph.
im=np.full((900,1400,3),(220,205,170),np.uint8)
cv2.rectangle(im,(0,650),(1399,899),(125,125,125),-1)
cv2.rectangle(im,(180,220),(1220,650),(155,190,220),-1)
for x in [220,400,900,1080]:
    cv2.rectangle(im,(x,300),(x+100,470),(110,85,55),-1)
cv2.rectangle(im,(480,210),(920,650),(80,110,150),-1)
cv2.rectangle(im,(555,370),(845,650),(45,55,65),-1)
cv2.putText(im,'COLLEGE FEST',(500,320),cv2.FONT_HERSHEY_SIMPLEX,1.35,(255,255,255),3,cv2.LINE_AA)
for x in [100,1300]:
    cv2.rectangle(im,(x-12,450),(x+12,690),(55,85,110),-1)
    cv2.circle(im,(x,420),100,(65,145,65),-1)
cv2.imwrite('fest_photo.jpg',im)
