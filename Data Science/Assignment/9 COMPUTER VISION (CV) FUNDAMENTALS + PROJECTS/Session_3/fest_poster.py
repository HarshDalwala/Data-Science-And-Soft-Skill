# Task 4 – Load and resize (prerequisite)
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('fest_photo.jpg')
if img is None:
    raise FileNotFoundError('fest_photo.jpg')
banner = cv2.resize(img, (1200, 900))
assert banner.shape == (900, 1200, 3)
assert cv2.imwrite('banner_base.jpg', banner)
img = cv2.imread('banner_base.jpg')
print('Banner shape:', img.shape)

# Task 1 – Square crop using slicing only
# Central subject in the sample; adjust coordinates for your own photo.
x1, y1 = 300, 150
post = img[y1:y1+600, x1:x1+600]
assert post.shape == (600, 600, 3)
assert cv2.imwrite('insta_post.jpg', post)
print('Post shape:', post.shape)

# Task 2 – Rotation and flip gallery
def rotate(image, angle):
    h, w = image.shape[:2]
    matrix = cv2.getRotationMatrix2D((w/2, h/2), angle, 1.0)
    return cv2.warpAffine(image, matrix, (w, h))

variants = [('Rotated +15°', rotate(img, 15)),
            ('Rotated -15°', rotate(img, -15)),
            ('Rotated 90°', rotate(img, 90)),
            ('Horizontal flip', cv2.flip(img, 1)),
            ('Vertical flip', cv2.flip(img, 0))]
fig, axes = plt.subplots(1, 5, figsize=(18, 4))
for ax, (label, image) in zip(axes, variants):
    ax.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    ax.set_title(label)
    ax.axis('off')
fig.tight_layout()
fig.savefig('variation_gallery.png', dpi=150, bbox_inches='tight')
plt.show()

# Task 3 – Portrait story function
def make_story(img):
    h, w = img.shape[:2]
    x, y = (w-450)//2, (h-800)//2
    portrait = img[y:y+800, x:x+450]
    assert portrait.shape == (800, 450, 3)
    rotated = rotate(portrait, 5)
    flipped = cv2.flip(rotated, 1)
    return cv2.resize(flipped, (1080, 1920))

story = make_story(img)
assert story.shape == (1920, 1080, 3)
assert cv2.imwrite('fest_story.jpg', story)
print('Story shape:', story.shape)