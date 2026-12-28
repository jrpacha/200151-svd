#!/usr/bin/env python

import matplotlib.pyplot as plt
import numpy as np
import numpy.linalg as LA
import pandas as pd
from PIL import Image

# line to delete
num_pixels = np.array([5, 25, 50, 75, 100, 500], dtype=np.int32)
FILE_IM = "koshka_svd.png"

imatge_gris = Image.open("koshka.jpg")
# imagen_gris = imagen.convert('LA') # No cal, la imatge ja és en B i N!

matriu_imatge = np.array(list(imatge_gris.get_flattened_data(band=0)), float)
matriu_imatge = matriu_imatge.reshape(imatge_gris.size[1], imatge_gris.size[0])
rk = LA.matrix_rank(matriu_imatge)

posicio = ((0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1))

fig, axes = plt.subplots(3, 2, figsize=(10, 15))


def main():
    """
    Aplicació de la descomposició SVD a la compressió d'una imatge, Es
    guarden les imatges obtingudes amb un nombre creixent de valors
    singulars es guarden en un fitxer .png, juntament amb la fotografia
    original.
    """

    U, D, V = LA.svd(matriu_imatge)

    m, n = matriu_imatge.shape

    pixels_total = m * n
    mn1 = m + n + 1

    print(f"Dimensions de la matriu U: {U.shape}")
    print(f"Dimensions de la matriu D: {D.shape}")
    print(f"Dimensions de la matriu V: {V.shape}")
    print()

    plt.subplots_adjust(bottom=0.1, top=0.9, wspace=0.2, hspace=0.1)
    plt.rc("figure", titlesize=20)  # Mida de la font per al títol
    plt.rcParams["font.size"] = 8

    taula = []
    fn = 0

    for i, p in zip(num_pixels, posicio):
        # Reconstruïm la imatge:
        imatge_rec = np.matrix(U[:, :i]) @ np.diag(D[:i]) @ np.matrix(V[:i, :])

        st = i * mn1
        taula.append([i, st, 100 * st / pixels_total])

        axes[p].imshow(imatge_rec, cmap="gray")

        fn += 1

        if i == num_pixels[-1]:
            titol = "Fig. %d. #VS = %d (de %d)" % (fn, np.count_nonzero(D), rk)
        else:
            titol = "Fig. %d. #VS = %d (de %d)" % (fn, i, rk)

        axes[p].set_title(titol)

    print("\t Taula de Compressió")
    taula_df = pd.DataFrame(taula, columns=["#VS", "#Components", "Ratio (%)"])
    print(taula_df)

    fig.savefig(FILE_IM, bbox_inches="tight")
    print(f"La imatge s'ha desat al fitxer {FILE_IM:s}")
    plt.close(fig)


if __name__ == "__main__":
    main()
