import tkinter as tk
from PIL import Image, ImageTk
import os
from Objet import Collection

INDEX_EQUIPEMENT = {
    "Katana_de_feu": {"slot": "arme", "atk": 25},
    "Epée_Divine": {"slot": "arme", "atk": 50},
    "Orbe_Démoniaque": {"slot": "arme", "atk": 100},
    "Casque_en_fer": {"slot": "casque", "def": 5},
    "Plastron_en_fer": {"slot": "plastron", "def": 10},
    "Jambières_en_fer": {"slot": "jambieres", "def": 7},
    "Bottes_en_fer": {"slot": "bottes", "def": 3},
    "Casque_Divin": {"slot": "casque", "def": 20},
    "Armure_Divine": {"slot": "plastron", "def": 40},
    "Jambières_Divines": {"slot": "jambieres", "def": 30},
    "Bottes_Divines": {"slot": "bottes", "def": 15},
    "Anneau_de_Vie": {"slot": "accessoire", "hp": 50},
    "Amulette_de_Mana": {"slot": "accessoire", "mp": 50},
    "Pendentif_Mixte": {"slot": "accessoire", "hp": 30, "mp": 30},
    "Bâton_en_bois": {"slot": "catalyseur", "magie": 15},
    "Sceptre_de_Glace": {"slot": "catalyseur", "magie": 40},
    "Bâton_du_Vide": {"slot": "catalyseur", "magie": 80},
    "Sceptre_Divin": {"slot": "catalyseur", "magie": 150}
}

class Statistique:
    def __init__(self, force, HP):
        self.force = force
        self.attaque = force
        self.defense = 0
        self.magie = 0
        self.HP = HP

class Inventaire:
    def __init__(self, perso):
        self.perso = perso
        self.stuff = []
        self.arme_eq = None
        self.casque_eq = None
        self.plastron_eq = None
        self.jambieres_eq = None
        self.bottes_eq = None
        self.accessoire_eq = None
        self.catalyseur_eq = None
        self.taille_max = 999
        self.taille = 0
        self.fenetre_ouverte = None

    def ajoute_item(self, Item):
        self.stuff.append(Item)
        self.taille += Item.taille

    def utiliser_objet(self, nom_obj):
        if nom_obj == "Légume":
            if self.perso.stats.HP < self.perso.max_hp:
                self.perso.stats.HP += 30
                if self.perso.stats.HP > self.perso.max_hp:
                    self.perso.stats.HP = self.perso.max_hp
                self.enlever_item(nom_obj)
                if self.perso.callback_message: self.perso.callback_message("Miam ! +30 PV", "#32CD32")

        elif nom_obj == "Potion_Mana":
            if self.perso.mp < self.perso.max_mp:
                self.perso.mp += 50
                if self.perso.mp > self.perso.max_mp:
                    self.perso.mp = self.perso.max_mp
                self.enlever_item(nom_obj)
                if self.perso.callback_message: self.perso.callback_message("Glouglou ! +50 MP", "#0088ff")

        # systeme d equipement
        if nom_obj in INDEX_EQUIPEMENT:
            slot = INDEX_EQUIPEMENT[nom_obj]["slot"]
            if slot == "arme":
                if self.arme_eq == nom_obj: self.arme_eq = None
                else: self.arme_eq = nom_obj
            elif slot == "casque":
                if self.casque_eq == nom_obj: self.casque_eq = None
                else: self.casque_eq = nom_obj
            elif slot == "plastron":
                if self.plastron_eq == nom_obj: self.plastron_eq = None
                else: self.plastron_eq = nom_obj
            elif slot == "jambieres":
                if self.jambieres_eq == nom_obj: self.jambieres_eq = None
                else: self.jambieres_eq = nom_obj
            elif slot == "bottes":
                if self.bottes_eq == nom_obj: self.bottes_eq = None
                else: self.bottes_eq = nom_obj
            elif slot == "accessoire":
                if self.accessoire_eq == nom_obj: self.accessoire_eq = None
                else: self.accessoire_eq = nom_obj
            elif slot == "catalyseur":
                if self.catalyseur_eq == nom_obj: self.catalyseur_eq = None
                else: self.catalyseur_eq = nom_obj

            if self.perso.callback_message:
                self.perso.callback_message("Equipement mis à jour !", "yellow")

        self.perso.recalculer_stats()
        if self.perso.callback_hud: self.perso.callback_hud()
        if self.fenetre_ouverte and self.fenetre_ouverte.winfo_exists():
            self.afficher_inventaire(True)

    def nom_de(self, item):
        # fonction pour eviter que ca crash selon la classe
        try: return item.obj
        except: return item.nature

    def enlever_item(self, nom_obj):
        for i in range(len(self.stuff)):
            if self.nom_de(self.stuff[i]) == nom_obj:
                self.taille -= self.stuff[i].taille
                self.stuff.pop(i)
                break

    def afficher_inventaire(self, refresh=False):
        if not refresh and self.fenetre_ouverte and self.fenetre_ouverte.winfo_exists():
            self.fenetre_ouverte.destroy()
            self.fenetre_ouverte = None
            return

        if self.fenetre_ouverte and self.fenetre_ouverte.winfo_exists():
            for widget in self.fenetre_ouverte.winfo_children():
                widget.destroy()
            win = self.fenetre_ouverte
        else:
            win = tk.Toplevel()
            self.fenetre_ouverte = win
            win.title("Sac")
            win.geometry("600x850")
            win.configure(bg="#2b2b2b")

        tk.Label(win, text="Mon Inventaire", font=("Arial", 16, "bold"), bg="#2b2b2b", fg="white").pack(pady=5)

        st = self.perso.stats
        texte_stats = f"ATK: {st.attaque} | DEF: {st.defense} | MAG: {st.magie}\n"
        texte_stats += f"PV: {int(st.HP)}/{self.perso.max_hp} | MP: {int(self.perso.mp)}/{self.perso.max_mp}\n\n"
        texte_stats += f"Arme: {self.arme_eq or '-'} | Cata: {self.catalyseur_eq or '-'}\n"
        texte_stats += f"Armure: {self.plastron_eq or '-'} | Acc: {self.accessoire_eq or '-'}"

        tk.Label(win, text=texte_stats, font=("Arial", 10, "bold"), bg="#2b2b2b", fg="#ffd700").pack(pady=5)

        grille = tk.Frame(win, bg="#2b2b2b")
        grille.pack()

        # on compte les items pour les regrouper
        comptes = {}
        for obj in self.stuff:
            n = self.nom_de(obj)
            if n in comptes:
                comptes[n]['qte'] += 1
            else:
                comptes[n] = {'item': obj, 'qte': 1}

        liste_valeurs = list(comptes.values())
        objets_equipes = [self.arme_eq, self.casque_eq, self.plastron_eq, self.jambieres_eq, self.bottes_eq, self.accessoire_eq, self.catalyseur_eq]

        index = 0
        for i in range(8):
            for j in range(8):
                case = tk.Frame(grille, width=65, height=65, bg="#1e1e1e", highlightbackground="#555", highlightthickness=2)
                case.grid(row=i, column=j, padx=2, pady=2)
                case.grid_propagate(False)

                if index < len(liste_valeurs):
                    data = liste_valeurs[index]
                    n_obj = self.nom_de(data['item'])

                    def clic(event, n=n_obj): self.utiliser_objet(n)

                    path = "../dossier_image/objets/" + n_obj + ".png"
                    if os.path.exists(path):
                        img = ImageTk.PhotoImage(Image.open(path).convert("RGBA").resize((45, 45), Image.NEAREST))
                        l = tk.Label(case, image=img, bg="#1e1e1e", cursor="hand2")
                        l.image = img
                        l.place(relx=0.5, rely=0.4, anchor="center")
                        l.bind("<Button-1>", clic)
                    else:
                        l = tk.Label(case, text=n_obj[:7], fg="white", bg="#1e1e1e", font=("Arial", 7))
                        l.place(relx=0.5, rely=0.4, anchor="center")
                        l.bind("<Button-1>", clic)

                    case.bind("<Button-1>", clic)
                    tk.Label(case, text="x"+str(data['qte']), bg="#1e1e1e", fg="#0f0", font=("Arial", 9)).place(relx=0.9, rely=0.9, anchor="se")

                    if n_obj in objets_equipes:
                        tk.Label(case, text="E", bg="#1e1e1e", fg="yellow", font=("Arial", 12, "bold")).place(relx=0.1, rely=0.1, anchor="nw")
                index += 1

class Personnage:
    def __init__(self, HP, force, nom, espèce):
        self.nom = nom
        self.espèce = espèce
        self.stats = Statistique(force, HP)

        self.max_hp_base = HP
        self.max_mp_base = 50
        self.max_hp = HP
        self.max_mp = 50
        self.mp = 50
        self.niveau = 1
        self.exp = 0
        self.exp_max = 50
        self.argent = 50

        self.callback_message = None
        self.callback_hud = None
        self.inventaire = Inventaire(self)
        self.collection = Collection()

    def recalculer_stats(self):
        self.stats.attaque = self.stats.force
        self.stats.defense = 0
        self.stats.magie = 0
        self.max_hp = self.max_hp_base
        self.max_mp = self.max_mp_base

        mes_equipements = [
            self.inventaire.arme_eq, self.inventaire.casque_eq, self.inventaire.plastron_eq,
            self.inventaire.jambieres_eq, self.inventaire.bottes_eq, self.inventaire.accessoire_eq,
            self.inventaire.catalyseur_eq
        ]

        for item in mes_equipements:
            if item in INDEX_EQUIPEMENT:
                stats_bonus = INDEX_EQUIPEMENT[item]
                if "atk" in stats_bonus: self.stats.attaque += stats_bonus["atk"]
                if "def" in stats_bonus: self.stats.defense += stats_bonus["def"]
                if "magie" in stats_bonus: self.stats.magie += stats_bonus["magie"]
                if "hp" in stats_bonus: self.max_hp += stats_bonus["hp"]
                if "mp" in stats_bonus: self.max_mp += stats_bonus["mp"]

    def prendre_degats(self, degats):
        vrais_degats = degats - self.stats.defense
        if vrais_degats <= 0:
            vrais_degats = 1
        self.stats.HP -= vrais_degats
        return vrais_degats

    def nouvelle_Item(self, Item):
        self.collection.découverte(Item)
        self.inventaire.ajoute_item(Item)

    def gagner_exp(self, montant):
        self.exp += montant
        level_up = False
        # si on monte de plusieurs niveaux d'un coup
        while self.exp >= self.exp_max:
            self.exp -= self.exp_max
            self.niveau += 1
            self.exp_max = int(self.exp_max * 1.5)
            self.max_hp_base += 15
            self.stats.force += 3
            level_up = True

        self.recalculer_stats()
        if level_up:
            self.stats.HP = self.max_hp
        return level_up