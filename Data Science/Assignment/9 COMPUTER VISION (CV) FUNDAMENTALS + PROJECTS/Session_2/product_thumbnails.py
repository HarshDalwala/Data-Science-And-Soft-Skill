from IPython.display import display
# Task 1 — Resize images
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
originals = []
thumbs = []
for i in range(1, 4):
    filename = f'item{i}.jpg'
    img = cv2.imread(filename)
    if img is None:
        raise FileNotFoundError(filename)
    h, w = img.shape[:2]
    new_h = round(h * 400 / w)
    thumb = cv2.resize(img, (400, new_h), interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'thumb_item{i}.jpg', thumb)
    originals.append(img)
    thumbs.append(thumb)
    print(filename, (w,h), '->', (400,new_h))

# Task 2 — Interpolation comparison
original = cv2.imread('thumb_item1.jpg')
h,w = original.shape[:2]
small = cv2.resize(original, (100, round(h*100/w)), interpolation=cv2.INTER_AREA)
methods = {'INTER_NEAREST':cv2.INTER_NEAREST, 'INTER_LINEAR':cv2.INTER_LINEAR, 'INTER_CUBIC':cv2.INTER_CUBIC}
results = []
fig, axes = plt.subplots(1,4,figsize=(15,4))
axes[0].imshow(cv2.cvtColor(original,cv2.COLOR_BGR2RGB)); axes[0].set_title('Original')
for ax,(name,method) in zip(axes[1:],methods.items()):
    enlarged = cv2.resize(small,(w,h),interpolation=method)
    mse = np.mean((original.astype(float)-enlarged.astype(float))**2)
    results.append({'method':name,'mse':mse})
    ax.imshow(cv2.cvtColor(enlarged,cv2.COLOR_BGR2RGB)); ax.set_title(f'{name}\nMSE: {mse:.2f}')
for ax in axes: ax.axis('off')
fig.tight_layout(); fig.savefig('interpolation_compare.png',dpi=150); plt.show()
comparison = pd.DataFrame(results).sort_values('mse').reset_index(drop=True)
comparison.to_csv('interpolation_report.csv',index=False)
display(comparison)

# Task 3 — Channel grid
fig,axes = plt.subplots(3,5,figsize=(15,10))
for i,img in enumerate(thumbs):
    b,g,r = cv2.split(img)
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    for j,(name,array) in enumerate(zip(['RGB','Grayscale','Red','Green','Blue'],[cv2.cvtColor(img,cv2.COLOR_BGR2RGB),gray,r,g,b])):
        axes[i,j].imshow(array,cmap=None if j==0 else 'gray',vmin=0,vmax=255)
        axes[i,j].set_title(f'Item {i+1}: {name}'); axes[i,j].axis('off')
fig.tight_layout(); fig.savefig('channels_grid.png',dpi=150); plt.show()

# Task 4 — Thumbnail report
rows=[]
for i,(original,img) in enumerate(zip(originals,thumbs),1):
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    b,g,r=cv2.split(img)
    assert img.nbytes == 3*gray.nbytes
    rows.append(dict(filename=f'item{i}.jpg',original_width=original.shape[1],original_height=original.shape[0],thumbnail_width=img.shape[1],thumbnail_height=img.shape[0],colour_bytes=img.nbytes,grayscale_bytes=gray.nbytes,mean_R=r.mean(),mean_G=g.mean(),mean_B=b.mean()))
report=pd.DataFrame(rows)
report.to_csv('thumb_report.csv',index=False)
display(report)
print('All memory assertions passed.')