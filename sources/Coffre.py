from Objet import Objet_simple, DICTIONNAIRE_OBJETS
import random

class CoffreObj:
    def __init__(self, x, y):
        self.position_x = x
        self.position_y = y
        self.est_ouvert = False
        self.est_vide = False

        # 1. On récupère la liste des raretés disponibles
        raretés = list(DICTIONNAIRE_OBJETS.keys())

        # 40% Commun, 25% Rare, 15% Special, 10% Epic, 5% Légendaire, 3% Mythique, 1.5% Divin, 0.5% Démoniaque
        poids = [40, 25, 15, 10, 5, 3, 1.5, 0.5]

        # 2. On tire au sort la rareté
        rareté_choisie = random.choices(raretés, weights=poids, k=1)[0]

        # 3. On pioche un objet au hasard PARMI la liste de cette rareté précise
        nom_item = random.choice(DICTIONNAIRE_OBJETS[rareté_choisie])

        # 4. On crée l'objet
        self.item_contenu = Objet_simple(nom_item, rareté_choisie)