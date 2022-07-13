import numpy as np
import noise
import matplotlib.pyplot as plt
from matplotlib import cm, colors

full_map = []
cmap = colors.ListedColormap(['blue','yellow','limegreen', 'green', 'grey','dimgrey'])
bounds=[-0.35,-0.308,-0.3,0.1,0.3,0.36,0.37]
norm = colors.BoundaryNorm(bounds, cmap.N)

def MapGen(width, height, scale):
    full_map = [[noise.pnoise2(i/scale, j/scale, octaves=6, persistence=0.5, lacunarity=2.0) for j in range(width)] for i in range(height)]

    return full_map

plt.imshow(MapGen(800, 800, 100), cmap=cmap, norm=norm)
plt.show()
