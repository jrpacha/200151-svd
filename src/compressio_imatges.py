#!/usr/bin/env python

import numpy as np
import numpy.linalg as LA
import pandas as pd 
from PIL import Image
import matplotlib.pyplot as plt

num_pixels = np.array([5,25,50,75,100,500], dtype = np.int32)

imatge_gris = Image.open('koshka.jpg')
#imagen_gris = imagen.convert('LA') # No cal, la imatge ja és en B i N!

matriu_imatge = np.array(list(imatge_gris.get_flattened_data(band=0)), float)
matriu_imatge = matriu_imatge.reshape(imatge_gris.size[1], imatge_gris.size[0])

U, D, V = LA.svd(matriu_imatge)

m,n = matriu_imatge.shape
rk = LA.matrix_rank(matriu_imatge)

pixels_total = m * n
mn1 = m + n + 1

print(f"Dimensions de la matriu U: {U.shape}")
print(f"Dimensions de la matriu D: {D.shape}")
print(f"Dimensions de la matriu V: {V.shape}")
print()

fig, axes = plt.subplots(3,2,figsize=(10,15))

plt.subplots_adjust(bottom = 0.1, top = 0.9, wspace=0.2, hspace=0.1)
plt.rc('figure', titlesize=20)  # fontsize of the figure title
plt.rcParams['font.size'] = 8

posicio = ((0,0),(0,1),(1,0),(1,1),(2,0),(2,1))
taula = []

for i, p in zip(num_pixels, posicio):
    # Reconstruïm la imatge:
    imatge_rec = np.matrix(U[:, :i]) @ np.diag(D[:i])  @ np.matrix(V[:i,:])
    
    st = i * mn1
    taula.append([i, st, 100 * st / pixels_total])

    axes[p].imshow(imatge_rec, cmap='gray')
    
    if i == num_pixels[-1]:
        titulo = "foto original--valors singulars = %s (de %d)" % (np.count_nonzero(D), rk)
    else:
        titulo = "valors singulars = %s (de %d)" % (i, rk)
    axes[p].set_title(titulo)

print("\t Taula de Compressió\n")
taula_df = pd.DataFrame(taula, columns = ["#VS", "#Components", "Ratio (%)"])
print(taula_df) 

fig.savefig('compressio_imatges.png', bbox_inches='tight')
plt.close(fig)


