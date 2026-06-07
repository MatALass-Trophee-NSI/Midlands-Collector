from random import *
from PIL import Image
import numpy as np
from Carre import *

class Carte:
    def __init__ (self,taille):
        self.taille=taille
        self.grille=[]
        self.carrepossible=[]
        for a in range(2):
            for b in range(2):
                for c in range(2):
                    for d in range(2):
                        if a+b+c+d != 1:
                            self.carrepossible+=[[a,b,c,d]]

        for i in range(self.taille):
            ligne=[]
            for j in range(self.taille):
                ligne.append(Carre('Base'))
            self.grille.append(ligne)

        for i in range(self.taille):
            ligne = []
            for j in range(self.taille):
                candidats = self.carrepossible.copy()

                if i > 0:
                     carre_nord = self.grille[i-1][j].getChemin()
                     for c in self.carrepossible :
                         if c == carre_nord: break
                     candidats = [c for c in candidats if c in self.grille[i-1][j].voisins()[1]]

                if j > 0:
                    carre_ouest = self.grille[i][j-1].getChemin()
                    for c in self.carrepossible :
                        if c == carre_ouest: break
                    candidats = [c for c in candidats if c in self.grille[i][j-1].voisins()[3]]

                if len(candidats) > 0:
                    carrechoisi = choice(candidats)
                else:
                    carrechoisi = [0,0,0,0]

                self.grille[i][j].setChemin(carrechoisi)

    def cree_biome (self):
        taille_biomes = []
        for i in range(50): taille_biomes.append(4)
        for i in range(25): taille_biomes.append(8)
        for i in range(10): taille_biomes.append(16)
        for i in range(10): taille_biomes.append(32)
        for i in range(5): taille_biomes.append(64)

        type_biome = [ "Forêt" , "Lac" , "Montagne" ]
        taille_b = choice(taille_biomes)

        if taille_b > 32: type_b = choice(type_biome)
        else: type_b = choice(type_biome[1:])

        a = randint(0,self.taille)
        b = randint(0,self.taille)
        for i in range(taille_b):
            for j in range(taille_b):
                if i+a > self.taille-1 or j+b > self.taille-1:
                    continue
                else:
                    self.grille[i+a][j+b].setNature(type_b)

    def get_typeVoisin(self,i,j) :
        t=""
        t += self.grille[i][j]._type[0]
        if i+1 >= self.taille : t+='B'
        else : t+= self.grille[i+1][j]._type[0]
        t += self.grille[i][j]._type[0]
        if j+1 >= self.taille : t+='B'
        else : t+= self.grille[i][j+1]._type[0]
        return t

    def spawn_joueur(self):
        cx = self.taille // 2
        cy = self.taille // 2
        m_x, m_y = cx, cy
        mini = 9999
        for j in range(self.taille):
            for i in range(self.taille):
                if sum(self.grille[j][i].getChemin()) > 0:
                    dist = abs(i - cx) + abs(j - cy)
                    if dist < mini:
                        mini = dist
                        m_x, m_y = i, j
        return m_x, m_y

    def spawn_bordure(self, dir_touche, x_avant, y_avant):
        t = self.taille
        if dir_touche == "haut":
            y = t - 1
            for k in range(t):
                if x_avant + k < t and sum(self.grille[y][x_avant + k].getChemin()) > 0: return x_avant + k, y
                if x_avant - k >= 0 and sum(self.grille[y][x_avant - k].getChemin()) > 0: return x_avant - k, y
        elif dir_touche == "bas":
            y = 0
            for k in range(t):
                if x_avant + k < t and sum(self.grille[y][x_avant + k].getChemin()) > 0: return x_avant + k, y
                if x_avant - k >= 0 and sum(self.grille[y][x_avant - k].getChemin()) > 0: return x_avant - k, y
        elif dir_touche == "gauche":
            x = t - 1
            for k in range(t):
                if y_avant + k < t and sum(self.grille[y_avant + k][x].getChemin()) > 0: return x, y_avant + k
                if y_avant - k >= 0 and sum(self.grille[y_avant - k][x].getChemin()) > 0: return x, y_avant - k
        elif dir_touche == "droite":
            x = 0
            for k in range(t):
                if y_avant + k < t and sum(self.grille[y_avant + k][x].getChemin()) > 0: return x, y_avant + k
                if y_avant - k >= 0 and sum(self.grille[y_avant - k][x].getChemin()) > 0: return x, y_avant - k

        return self.spawn_joueur()