# Splits the target picture into the layers a marker artist would draw.
import numpy as np, cv2
from PIL import Image
im = np.asarray(Image.open('target.png').convert('RGB')); H, W, _ = im.shape
lab = cv2.cvtColor(im, cv2.COLOR_RGB2LAB).astype(float); L = lab[..., 0] * 100 / 255; A = lab[..., 1] - 128; B = lab[..., 2] - 128
chroma = np.hypot(A, B)
light = (L > 88) & (chroma < 8)
n, lbl = cv2.connectedComponents(light.astype(np.uint8))
border = set(np.unique(np.concatenate([lbl[0], lbl[-1], lbl[:, 0], lbl[:, -1]]))) - {0}
bg = np.isin(lbl, list(border))
fig = ~bg
yy, xx = np.mgrid[0:H, 0:W]
dark = fig & (L < 24)
thick = cv2.morphologyEx(dark.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23))).astype(bool)
outline = dark & ~thick
G = np.zeros((H, W), np.uint8)   # group id
names = ['bg', 'outline', 'skin', 'hair', 'shirt', 'jeans', 'shoes', 'eyes', 'cheeks']
gid = {k: i for i, k in enumerate(names)}
rest = fig & ~outline
eyebox = (((xx-346)/84)**2 + ((yy-594)/84)**2 < 1) | (((xx-610)/84)**2 + ((yy-594)/84)**2 < 1) | ((yy > 448) & (yy < 516) & (((xx > 282) & (xx < 442)) | ((xx > 512) & (xx < 690))))
shoebox = yy > 1440
skin = rest & (L > 55) & (A > 4) & (B > 8) & ~shoebox
pink = rest & (A > 18) & (L > 45) & (L < 85) & ((yy > 600) & (yy < 760)) & (xx > 250) & (xx < 720)
blue = rest & (B < -6) & ~shoebox
neutral_dark = rest & (chroma < 10) & (L < 35) & (yy > 780) & (yy < 1060) & (xx > 300) & (xx < 660)
G[rest] = gid['hair']
G[skin] = gid['skin']
G[rest & eyebox & ~skin] = gid['eyes']
G[neutral_dark] = gid['shirt']
G[blue] = gid['jeans']
G[rest & (yy > 1140) & ~shoebox & (G == gid['hair'])] = gid['jeans']
G[rest & shoebox] = gid['shoes']
G[pink] = gid['cheeks']
G[outline] = gid['outline']; G[bg] = 0
np.save('groups.npy', G)
pal = np.array([(255,255,255),(0,0,0),(255,190,150),(150,90,40),(80,80,80),(60,110,220),(200,0,200),(0,200,0),(255,90,140)], np.uint8)
Image.fromarray(pal[G]).resize((W // 2, H // 2), Image.NEAREST).save('/tmp/claude-0/s/290682728775/scratchpad/seg2.png')
for k, i in gid.items(): print(k, int((G == i).sum()))
