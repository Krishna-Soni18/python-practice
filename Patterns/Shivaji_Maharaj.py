import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy import ndimage as ndi
from PIL import Image

photo = np.array(Image.open("maharaj.png").convert("RGB"))

solid = np.max(photo, axis=2) > 30

ys, xs = np.where(solid)
i = np.random.choice(len(xs),12000)

P = np.c_[xs[i],-ys[i]].astype(float)
P-= P.mean(0)
P /= np.abs(P[:, 1]).max()

dust = P * (2.4 + np.random.rand(len(P),1))

fig, ax = plt.subplots(facecolor="#0b0b0f")
ax.set(xlim=(-1.3, 1.3),ylim=(-1.3,1.3),aspect=1)
ax.axis("Off")

dots = ax.scatter(*dust.T, s=2, c="#ff8c1a")    


def frame(f):
    k = min(f / 70, 1)** 0.65
    dots.set_offsets(dust + (P - dust) * k)
    return (dots,)

ani = FuncAnimation(fig, frame, 260, interval=33, blit=False)
plt.show()
