from PIL import Image
import numpy as np
from scipy.ndimage import convolve

from edgeDetector import *
from filter import *
from moments import *

# Charger le PNG
img = Image.open("images/ligne.png")

# Convertir en matrice NumPy
img_gray = img.convert("L")
mat_gray = np.array(img_gray)
avg = np.average(mat_gray)


np.set_printoptions(threshold=np.inf)
np.set_printoptions(threshold=np.inf, linewidth=np.inf)




mat_gaus = gaussian_fileter(mat_gray)
mat_edge = sobel_edgeDetector(mat_gaus)

hu, mu, center, mo = moments(mat_edge)

print(hu, mu, center, mo)