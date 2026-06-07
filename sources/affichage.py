from random import *
from PIL import Image
import numpy as np
from Carre import *
from Carte import *
import tkinter as tk

# ================== FONCTIONS ==================

def generer_carte(n=90, type_map="Normale"):
    """Génère la carte et retourne l'objet Carte et l'image PIL assemblée"""
    c = Carte(n)
    b = int(n / 10)
    for _ in range(b):
        c.cree_biome()

    def assembler_images(c):
        taille_image = 60  # Taille d'un bloc
        taille_totale = n * taille_image
        grande_image = Image.new('RGB', (taille_totale, taille_totale))

        for i in range(n):
            for j in range(n):
                nom_image = c.grille[i][j].getNom_chemin()
                nom_voisin = c.get_typeVoisin(i,j)

                # --- CHOIX DU DOSSIER SELON LE TYPE DE MAP ---
                if type_map == "Pourriture":
                    # Va chercher dans ton nouveau dossier
                    chemin_dossier = f'../dossier_image/Pourriture/{nom_image}.jpg'
                else:
                    # Reste classique
                    chemin_dossier = f'../dossier_image/Base/{nom_voisin}/{nom_image}.jpg'

                try:
                    img = Image.open(chemin_dossier)
                    img = img.resize((taille_image, taille_image))
                    grande_image.paste(img, (j * taille_image, i * taille_image))
                except FileNotFoundError:
                    fond = Image.new('RGB', (taille_image, taille_image), (0, 0, 0))
                    grande_image.paste(fond, (j * taille_image, i * taille_image))
        return grande_image

    result = assembler_images(c)
    result.save("grande_image.png")
    return c, result

def creer_fenetre(image_pil):
    """Crée la fenêtre Tkinter et le canvas avec l'image de la carte"""
    root = tk.Tk()
    root.title("Carte du jeu")

    img_tk = tk.PhotoImage(master=root, file="grande_image.png")
    canvas = tk.Canvas(root, width=img_tk.width(), height=img_tk.height())
    canvas.pack()
    canvas.create_image(0, 0, image=img_tk, anchor="nw")

    canvas.img_tk = img_tk  # garder la référence
    return root, canvas, img_tk

# ================== SECURITE LANCEMENT DIRECT ==================
if __name__ == "__main__":
    print("Test de génération de carte en mode aperçu")
    c, img = generer_carte(n=10)
    img.show()
    print("Aperçu de la carte généré. Ne pas lancer la fenêtre Tkinter ici.")