import cv2
import numpy as np

import os

def proportion_rouille(chemin_image):
    image = cv2.imread(chemin_image)

    if image is None:
        print("Error: Image non trouver.")
        exit()

    # conversion de l'image en HSV
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # definition des plages de couleurs pour la rouille
    inf_rouille = np.array([5, 50, 40])
    sup_rouille = np.array([25, 255, 255])

    # creation du masque pour la rouille
    mask_rouille = cv2.inRange(hsv_image, inf_rouille, sup_rouille)

    # nettoyer le masque avec des operations morphologiques
    kernel = np.ones((5, 5), np.uint8)

    mask_rouille = cv2.morphologyEx(mask_rouille, cv2.MORPH_OPEN, kernel)
    mask_rouille = cv2.morphologyEx(mask_rouille, cv2.MORPH_CLOSE, kernel)

    # application du masque pour extraire les regions de rouille
    resultat = cv2.bitwise_and(image, image, mask=mask_rouille)

    rust_pixels = cv2.countNonZero(mask_rouille)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    _, mask_leaf = cv2.threshold(
        gray,
        230,
        255,
        cv2.THRESH_BINARY_INV
    )

    leaf_pixels = cv2.countNonZero(mask_leaf)

    x1 = rust_pixels/leaf_pixels

    # print(f"Nombre de pixels de rouille: {rust_pixels}")
    # print(f"Nombre de pixels de feuille: {leaf_pixels}")
    # print(f"Proportion de rouille : {x1:.2f}")
    return x1

    # cv2.imshow("Image originale", image)
    # cv2.imshow("Masque rouille", mask_rouille)
    # cv2.imshow("Resultat", resultat)
    # cv2.imshow("Feuille", mask_leaf)

    # cv2.waitKey(0)
    # cv2.destroyAllWindows()

def proportion_rouille_type(dossier):

    proportion = []

    for fichier in os.listdir(dossier):
        chemin_image = os.path.join(dossier, fichier)

        # Vérifie que c'est bien un fichier
        if os.path.isfile(chemin_image):
            # print("Traitement :", chemin_image)
            x1 = proportion_rouille(chemin_image)
            # print(f"Proportion de rouille : {x1:.2f}")
            proportion.append(x1)

    return proportion