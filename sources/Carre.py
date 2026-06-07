class Carre :
    def __init__ (self,nature,chemin=None,voisinN = None , voisinS = None , voisinO = None , voisinE = None , image = "" , taille_biome = None):
        self._type = nature
        self._taille_biome = taille_biome 
        self._chemin = chemin
        self._voisinN = voisinN
        self._voisinS = voisinS
        self._voisinO = voisinO
        self._voisinE = voisinE
        self._image = image
        self._carrepossible = []
        for a in range(2):
            for b in range(2):
                for c in range(2):
                    for d in range(2):
                        if a+b+c+d != 1:
                            self._carrepossible+=[[a,b,c,d]]
        
    def getNature(self):
        """ get de la nature du carre"""
        return self._type
        
    def getChemin(self):
        return self._chemin
        
    def getVoisin(self,quel_voisin):
        if quel_voisin=='N':
            return self._voisinN
        elif quel_voisin == 'S' :
            return self._voisinS
        elif quel_voisin == 'O':
            return self._voisinO
        elif quel_voisin == 'E':
            return self._voisinE
    def getCarrepossible (self) :
        return self._carrepossible
        
    def getNom_chemin (self):
        nom=''
        if self._chemin[0] == 1 :
            nom+='N'
        else :
            nom+='_'
        if self._chemin[1] == 1 :
            nom+='S'
        else :
            nom+='_'
        if self._chemin[2] == 1 :
            nom+='O'
        else :
            nom+='_'
        if self._chemin[3] == 1 :
            nom+='E'
        else :
            nom+='_'
            
        return nom
    
    def setNature(self,nouv_nature):
        self._type = nouv_nature
    
    def setChemin(self,nouv_chemin):
        self._chemin = nouv_chemin
        
    def setVoisin(self,nouv_voisinN , nouv_voisinS , nouv_voisinO , nouv_voisinE):
        self._voisinN = nouv_voisinN
        self._voisinS = nouv_voisinS
        self._voisinO = nouv_voisinO
        self._voisinE = nouv_voisinE

    def voisins(self):
        """
        Retourne une liste de voisin N, S, O, E 
        c'est une liste de carrés compatibles.
        """
        N = []
        S = []
        O = []
        E = []
        for c in self._carrepossible:
            if self._chemin[0] == c[1]:
                N.append(c)
            if self._chemin[1] == c[0]:
                S.append(c)
            if self._chemin[2] == c[3]:
                O.append(c)
            if self._chemin[3] == c[2]:
                E.append(c)
                
        return [N,S,O,E]
