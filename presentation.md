# Présentation du projet : The Midland's Collector (RPG 2D)

## 1. Description synthétique
Notre projet est un jeu de rôle (RPG) en deux dimensions, en vue de dessus. Le joueur incarne un aventurier devant explorer un monde généré aléatoirement pour accomplir une quête : compléter l'Index de tous les objets existants. 

Le jeu intègre de nombreuses mécaniques :
- Une génération procédurale de la carte (algorithme de création de chemins et biomes).
- Un système de combat en temps réel (corps-à-corps et magie).
- Des ennemis dotés d'une intelligence artificielle (déplacements autonomes et collisions).
- Un système d'inventaire, d'équipement et d'artisanat (crafting).
- Des marchands et des coffres au butin aléatoire (basé sur des probabilités).

## 2. Répartition des tâches
Nous étions un groupe de trois élèves sur ce projet. Bien que nous ayons travaillé ensemble sur la conception globale, nous nous sommes répartis les pôles de développement :
- **Pablo** : Gestion de l'interface graphique (`tkinter`), moteur du jeu (boucle temporelle), intégration finale et création de certains assets graphiques (Pixel Art).
- **Ethan** : Conception de l'algorithme de génération de la carte (`Carte.py`, `Carre.py`), gestion mathématique, architecture de la Programmation Orientée Objet (POO), bases de données des objets (dictionnaires) et équilibrage des statistiques du jeu.
- **Ewen** : Création des assets graphiques (Pixel Art) et participation à l'architecture de la Programmation Orientée Objet (POO).

## 3. Choix techniques et Architecture
Pour maintenir un code lisible et évolutif, nous avons exploité la pensée générale de la **Programmation Orientée Objet (POO)**. Le projet est scindé en plusieurs modules :
- **L'interface et le Contrôleur (`principale.py`)** : Gère la fenêtre `tkinter`, le Canvas, la caméra (minimap) et la programmation événementielle (écoute du clavier/souris).
- **La Génération Procédurale (`Carte.py`, `Carre.py` et `affichage.py`)** : Ces fichiers gèrent la création mathématique et visuelle du monde. La classe `Carre` définit une tuile. La classe `Carte` génère une matrice (liste de listes) et s'assure par algorithme que les chemins se connectent logiquement. Enfin, `affichage.py` traduit cette matrice en assemblant les images pour le rendu visuel final.
- **La Logique Métier (`stats_personnage.py` / `mob.py`)** : Gère les entités. Nous avons utilisé le concept de *Composition* (le Personnage possède une instance d'`Inventaire`). L'IA des monstres analyse la matrice de la carte pour trouver son chemin et éviter les obstacles.
- **La Base de données (`Objet.py`)** : Utilisation intensive des `Dictionnaires` Python pour stocker les attributs des objets avec une complexité d'accès en temps constant $O(1)$.

## 4. Défis rencontrés
Le plus grand défi a été de gérer la boucle temporelle asynchrone (`root.after`) sans faire geler l'interface graphique. Nous avons également dû résoudre des problèmes de "Boucles infinies" lors de la génération de coffres sur des cartes trop fermées, et gérer avec précision le système de collisions dans notre matrice à deux dimensions.

## 5. Inspirations 
- **Hollow Knight** : Nous nous sommes inspirés du design du "Chevalier" (le protagoniste de ce jeu vidéo) pour réaliser les sprites du personnage que l'on incarne.
-**Terraria** : Stardust staff and armor dans le jeux terraria (armure divine et sceptre divin)