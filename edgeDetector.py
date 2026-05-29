import numpy as np
from scipy.ndimage import convolve


def prewitt_edgeDetector(mat_gray):
    prewitt_x = np.array([
        [1, 0, -1],
        [1, 0, -1],
        [1, 0, -1],
    ])
    prewitt_y = np.array([
        [1, 1, 1],
        [0, 0, 0],
        [-1, -1, -1],
    ])

    px = convolve(mat_gray, prewitt_x)
    py = convolve(mat_gray, prewitt_y)

    mat_result = np.hypot(px, py) #gradiant prewitt

    # seuillage
    mat_result = (mat_result > 50).astype(np.uint8)

    return mat_result


def sobel_edgeDetector(mat_gray):
    sobel_x = np.array([
        [1, 0, -1],
        [2, 0, -2],
        [1, 0, -1],
    ])
    sobel_y = np.array([
        [1, 2, 1],
        [0, 0, 0],
        [-1, -2, -1],
    ])

    sx = convolve(mat_gray, sobel_x)
    sy = convolve(mat_gray, sobel_y)

    mat_result = np.hypot(sx, sy) #gradiant sobel

    # seuillage
    mat_result = (mat_result > 100).astype(np.uint8)

    return mat_result