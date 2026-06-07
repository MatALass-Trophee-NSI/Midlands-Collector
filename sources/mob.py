import random
from Objet import Objet_simple, DICTIONNAIRE_OBJETS

class Monstre:
    def __init__(self, nom_fichier_image):
        self.est_vivant = True
        self.nom_fichier = nom_fichier_image # sert pour afficher l'image sur la carte

        if nom_fichier_image == "slime_arc_en_ciel.png":
            self.nom = "Slime Arc-en-Ciel"
            self.hp = 100
            self.attaque = 15
            self.poids_loot = [0, 5, 10, 30, 30, 15, 8, 2]
        elif nom_fichier_image == "slime_montagne.png":
            self.nom = "Slime Rocheux"
            self.hp = 40
            self.attaque = 5
            self.poids_loot = [20, 40, 20, 10, 7, 2, 1, 0]
        elif nom_fichier_image == "slime_lac.png":
            self.nom = "Slime d'Eau"
            self.hp = 30
            self.attaque = 4
            self.poids_loot = [40, 30, 15, 10, 4, 1, 0, 0]
        else:
            self.nom = "Slime Normal"
            self.hp = 20
            self.attaque = 2
            self.poids_loot = [70, 20, 7, 2, 1, 0, 0, 0]

    def generer_loot(self):
        # choix de la rarete avec les probabilités
        raretés = list(DICTIONNAIRE_OBJETS.keys())
        rareté_choisie = random.choices(raretés, weights=self.poids_loot, k=1)[0]
        nom_item = random.choice(DICTIONNAIRE_OBJETS[rareté_choisie])
        return Objet_simple(nom_item, rareté_choisie)

    def ia_mouvement(self, mx, my, grille, coffres, shop, boss, case_x, case_y):
        # on recup le chemin pour savoir ou le mob peut aller
        ch = grille[my][mx].getChemin()
        directions = []

        # 0: nord, 1: sud, 2: ouest, 3: est
        if ch[0]==1 and my > 0: directions.append((0, -1))
        if ch[1]==1 and my < len(grille)-1: directions.append((0, 1))
        if ch[2]==1 and mx > 0: directions.append((-1, 0))
        if ch[3]==1 and mx < len(grille)-1: directions.append((1, 0))

        directions_valides = []
        for dx, dy in directions:
            nx, ny = mx+dx, my+dy
            bloque = False

            # le mob ne marche pas sur les objets de la map
            for cf in coffres:
                if cf["x"] == nx and cf["y"] == ny:
                    bloque = True
            if shop and shop["x"] == nx and shop["y"] == ny:
                bloque = True
            if boss and boss["x"] <= nx <= boss["x"]+1 and boss["y"] <= ny <= boss["y"]+1:
                bloque = True

            if not bloque:
                directions_valides.append((dx, dy))

        # si il peut bouger
        if len(directions_valides) > 0:
            dx, dy = random.choice(directions_valides)
            nmx, nmy = mx + dx, my + dy

            if nmx == case_x and nmy == case_y:
                return "attaque" # il fonce sur le joueur
            else:
                return (nmx, nmy)

        return (mx, my) # il reste sur place