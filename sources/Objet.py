import tkinter as tk
from PIL import Image, ImageTk
import os
import random

DICTIONNAIRE_OBJETS = {
    "Commun": ["Rondin_de_bois", "Insecte", "Casque_en_fer", "Bottes_en_fer", "Bâton_en_bois"],
    "Rare": ["Légume", "Torche", "Plastron_en_fer", "Jambières_en_fer", "Potion_Mana", "Sceptre_de_Glace"],
    "Special": ["Boule_De_Slime", "Anneau_de_Vie"],
    "Epic": ["Poudre_Noir", "Amulette_de_Mana", "Bâton_du_Vide"],
    "Légendaire": ["Statuette", "Pendentif_Mixte", "Armure_Divine", "Casque_Divin"],
    "Mythique": ["Katana_de_feu", "Jambières_Divines", "Bottes_Divines"],
    "Divin": ["Epée_Divine", "Sceptre_Divin"],
    "Démoniaque": ["Orbe_Démoniaque"]
}

DESCRIPTIONS = {
    "Rondin_de_bois": "Un bout de bois classique.",
    "Insecte": "Une petite bestiole qui traînait.",
    "Légume": "Une racine bonne pour la santé.",
    "Torche": "Sert à s'éclairer.",
    "Boule_De_Slime": "Un truc gélatineux.",
    "Poudre_Noir": "Attention ça explose !",
    "Statuette": "Objet en or de grande valeur.",
    "Katana_de_feu": "Epée enflammée magique.",
    "Epée_Divine": "L'arme des anciens dieux.",
    "Orbe_Démoniaque": "Artefact sombre et maudit.",
    "Casque_en_fer": "Protège la tête.",
    "Plastron_en_fer": "Bonne armure de base.",
    "Jambières_en_fer": "Pour protéger les genoux.",
    "Bottes_en_fer": "Des bottes très lourdes.",
    "Potion_Mana": "Rend 50 points de mana.",
    "Anneau_de_Vie": "Donne beaucoup de vie.",
    "Amulette_de_Mana": "Augmente le mana max.",
    "Pendentif_Mixte": "Equilibre entre vie et magie.",
    "Casque_Divin": "Casque légendaire.",
    "Armure_Divine": "La meilleure protection.",
    "Jambières_Divines": "Legeres et très dures.",
    "Bottes_Divines": "Pour marcher très vite.",
    "Bâton_en_bois": "Baton de magie nul.",
    "Sceptre_de_Glace": "Gèle l'air autour.",
    "Bâton_du_Vide": "Sceptre de magie sombre.",
    "Sceptre_Divin": "Sceptre surpuissant."
}

def generer_stock_boutique(type_de_carte, dico_prix):
    stock = []
    # liste au cas ou pour eviter que ca plante
    objets_secours = ["Potion_Mana", "Légume", "Torche", "Casque_en_fer", "Bâton_en_bois"]

    try:
        nb_objets = random.randint(4, 7)
        for i in range(nb_objets):
            chance = random.randint(1, 100)
            if type_de_carte == "Pourriture":
                if chance < 10: rarete = "Mythique"
                elif chance < 30: rarete = "Légendaire"
                else: rarete = "Epic"
            else:
                if chance < 10: rarete = "Epic"
                elif chance < 40: rarete = "Special"
                else: rarete = "Rare"

            if rarete in DICTIONNAIRE_OBJETS and len(DICTIONNAIRE_OBJETS[rarete]) > 0:
                nom = random.choice(DICTIONNAIRE_OBJETS[rarete])
            else:
                nom = random.choice(objets_secours)
                rarete = "Rare"

            prix = dico_prix.get(rarete, 10) * 2
            stock.append({"nom": nom, "rarete": rarete, "qte": 1, "prix": prix})
    except:
        for obj in objets_secours:
            stock.append({"nom": obj, "rarete": "Rare", "qte": 1, "prix": 20})

    return stock

class Collection:
    def __init__(self):
        self.découvert = {}
        for r in DICTIONNAIRE_OBJETS.keys():
            self.découvert[r] = []
        self.fenetre_ouverte = None

    def découverte(self, Item):
        if Item.obj not in self.découvert[Item.rareté]:
            self.découvert[Item.rareté].append(Item.obj)

    def afficher_details(self, nom_obj, rarete, couleur):
        pop = tk.Toplevel()
        pop.title("Infos")
        pop.geometry("300x200")
        pop.configure(bg="#1a1a2e")
        pop.grab_set() # force a cliquer sur cette fenetre

        tk.Label(pop, text=nom_obj.replace("_", " "), font=("Arial", 16, "bold"), bg="#1a1a2e", fg=couleur).pack(pady=10)
        tk.Label(pop, text="Rareté : " + rarete, font=("Arial", 10, "italic"), bg="#1a1a2e", fg="lightgrey").pack(pady=5)

        txt_desc = DESCRIPTIONS.get(nom_obj, "Pas d'infos.")
        tk.Label(pop, text=txt_desc, font=("Arial", 11), bg="#1a1a2e", fg="white", wraplength=260).pack(pady=15)

    def afficher_collection(self):
        if self.fenetre_ouverte and self.fenetre_ouverte.winfo_exists():
            self.fenetre_ouverte.destroy()
            self.fenetre_ouverte = None
            return

        win = tk.Toplevel()
        self.fenetre_ouverte = win
        win.title("Index")
        win.geometry("1050x550")
        win.configure(bg="#0f0f1a")
        tk.Label(win, text="Index des Objets", font=("Arial", 18, "bold"), bg="#0f0f1a", fg="#ffd700").pack(pady=15)

        canv = tk.Canvas(win, bg="#0f0f1a", highlightthickness=0)
        canv.pack(side="left", fill="both", expand=True)

        barre = tk.Scrollbar(win, orient="vertical", command=canv.yview)
        barre.pack(side="right", fill="y")
        canv.configure(yscrollcommand=barre.set)

        cadre = tk.Frame(canv, bg="#0f0f1a")
        canv.create_window((0,0), window=cadre, anchor="nw")

        couleurs = {"Commun": "#ffffff", "Rare": "#0070dd", "Special": "#1eff00", "Epic": "#a335ee", "Légendaire": "#ff8000", "Mythique": "#ff0000", "Divin": "#ffd700", "Démoniaque": "#8b0000"}

        l = 0
        c = 0

        for rarete, items in DICTIONNAIRE_OBJETS.items():
            for nom in items:
                est_trouve = nom in self.découvert[rarete]
                coul = couleurs.get(rarete, "white") if est_trouve else "#333"
                fond = "#16213e" if est_trouve else "#000"

                case = tk.Frame(cadre, width=140, height=170, bg=fond, highlightbackground=coul, highlightthickness=2)
                case.grid(row=l, column=c, padx=8, pady=8)
                case.grid_propagate(False)

                if est_trouve:
                    def clic_objet(e, n=nom, r=rarete, co=coul):
                        self.afficher_details(n, r, co)

                    case.bind("<Button-1>", clic_objet)
                    chemin_img = "../dossier_image/objets/" + nom + ".png"

                    if os.path.exists(chemin_img):
                        im = ImageTk.PhotoImage(Image.open(chemin_img).convert("RGBA").resize((80, 80), Image.NEAREST))
                        lab = tk.Label(case, image=im, bg=fond, cursor="hand2")
                        lab.image = im
                        lab.place(relx=0.5, rely=0.35, anchor="center")
                        lab.bind("<Button-1>", clic_objet)
                    else:
                        tk.Label(case, text="[IMG]", fg="grey", bg=fond).place(relx=0.5, rely=0.35, anchor="center")

                    tk.Label(case, text=nom.replace("_", " "), bg=fond, fg=coul, font=("Arial", 9, "bold"), wraplength=120).place(relx=0.5, rely=0.75, anchor="center")
                else:
                    tk.Label(case, text="?", bg=fond, fg="#444", font=("Arial", 30)).place(relx=0.5, rely=0.4, anchor="center")

                c += 1
                if c >= 7:
                    c = 0
                    l += 1

        cadre.update_idletasks()
        canv.config(scrollregion=canv.bbox("all"))

class Objet_simple:
    def __init__(self, nature, rareté):
        self.obj = nature
        self.rareté = rareté
        self.taille = 1