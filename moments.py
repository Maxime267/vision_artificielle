import numpy as np


def moments(mat_edge):
    #moment = aire (nb pixels)
    m0 = np.sum(mat_edge)

    xs, ys = np.meshgrid(np.arange(mat_edge.shape[1]),
                         np.arange(mat_edge.shape[0]))

    m10 = np.sum(xs * mat_edge)
    m01 = np.sum(ys * mat_edge)

    x_bar = m10 / m0
    y_bar = m01 / m0

    #centre de masse (ou est la forme)
    center = np.array([x_bar, y_bar])

    dx = xs - x_bar
    dy = ys - y_bar

    #moment centré (quelle est sa forme)
    # positif → structure ↗
    # négatif → structure ↘
    # proche de 0 → symétrie horizontale/verticale
    mu11 = np.sum((dx * dy) * mat_edge) #diagonale
    mu20 = np.sum(dx**2 * mat_edge) #largeur
    mu02 = np.sum(dy**2 * mat_edge) #hauteur

    #normalisation de l'ordre de grandeur (ne dépend plus de la taille de l'image)
    mu11 = mu11 / (m0 ** 2)
    mu20 = mu20 / (m0 ** 2)
    mu02 = mu02 / (m0 ** 2)

    mu = np.array([mu11, mu20, mu02])

    ### Hu (indépendant de la rotation)

    I1 = mu20 + mu02 #taille global
    I2 = (mu20 - mu02)**2 + 4 *(mu11**2)

    hu = np.array([I1, I2])

    return hu, mu, center, m0 #forme, pos, aire