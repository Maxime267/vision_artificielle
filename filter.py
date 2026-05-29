import numpy as np
from scipy.ndimage import convolve

def gaussian_fileter(mat_gray):
    filter = (1/16)*np.array(
        [[1,2,1],
         [2,4,2],
         [1,2,1]]
                             )
    mat_result = convolve(mat_gray, filter)
    return mat_result