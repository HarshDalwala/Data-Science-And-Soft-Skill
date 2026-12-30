# Task 3 — Prepare clean and noisy images
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def load(path):
    img = cv2.imread(path)
    if img is None: raise FileNotFoundError(path)
    return img
img = load('notebook_page.jpg')
h,w = img.shape[:2]
clean = cv2.cvtColor(cv2.resize(img,(800,round(h*800/w)),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
cv2.imwrite('page_clean.png',clean)
np.random.seed(42)
noisy = np.clip(clean.astype(float)+np.random.normal(0,25,clean.shape),0,255).astype('uint8')
cv2.imwrite('page_noisy.png',noisy)
print('Noisy PSNR:',cv2.PSNR(clean,noisy))

# Task 4 — Compare denoising filters
filters = {'Average':cv2.blur(noisy,(5,5)), 'Gaussian':cv2.GaussianBlur(noisy,(5,5),sigmaX=0), 'Median':cv2.medianBlur(noisy,5)}
report = pd.DataFrame([{'filter':k,'psnr':cv2.PSNR(clean,v)} for k,v in filters.items()]).sort_values('psnr',ascending=False)
print(report.to_string(index=False))
report.to_csv('denoise_report.csv',index=False)
best = filters[report.iloc[0]['filter']]
cv2.imwrite('page_best_denoised.png',best)
fig, axes = plt.subplots(1,3,figsize=(15,5))
for ax,(name,im) in zip(axes,filters.items()):
    ax.imshow(im,cmap='gray',vmin=0,vmax=255); ax.set_title(f'{name}: {cv2.PSNR(clean,im):.2f} dB'); ax.axis('off')
fig.tight_layout(); fig.savefig('denoise_compare.png'); plt.show()

# Task 1 — Canny threshold comparison
blurred = cv2.GaussianBlur(best,(5,5),0)
fig,axes = plt.subplots(1,3,figsize=(15,5))
for ax,(low,high) in zip(axes,[(50,100),(100,200),(150,250)]):
    edges = cv2.Canny(blurred,low,high)
    cv2.imwrite(f'edges_{low}_{high}.png',edges)
    ax.imshow(edges,cmap='gray'); ax.set_title(f'{low}, {high}: {np.count_nonzero(edges)} edge pixels'); ax.axis('off')
fig.tight_layout(); fig.savefig('canny_thresholds.png'); plt.show()

# Task 2 — Edge density report
def edge_density(path,low,high):
    gray = cv2.imread(str(path),cv2.IMREAD_GRAYSCALE)
    if gray is None: raise FileNotFoundError(path)
    edges = cv2.Canny(cv2.GaussianBlur(gray,(5,5),0),low,high)
    return 100*np.count_nonzero(edges)/edges.size
edge_report = pd.DataFrame([{'filename':p,'edge_density_percent':edge_density(p,100,200)} for p in ['wall.jpg','desk.jpg','shelf.jpg']])
edge_report.to_csv('edge_report.csv',index=False)
print(edge_report.to_string(index=False))