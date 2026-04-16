from typing import ValuesView


class Carte:
    PIQUE = "spade"
    COEUR = "heart"
    CARREAU = "diamond"
    TREFLE = "club"
    
    couleur = ['TREFLE', 'CARREAU', 'COEUR', 'PIQUE']
    valeur = [None, 'as', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'valet', 'dame', 'roi']


    def __init__(self, valeur, couleur):
        self._valeur = valeur
        self._couleur = couleur

    def image(self):
        return "resources/Playing_card_" + self._couleur + "_" + str(self._valeur) + ".gif"
    
    def __str__(self):
        return '%s de %s' % (Carte.valeur[self.valeur],
                             Carte.couleur[self.couleur])
carteAs = Carte("as", "PIQUE")
carteAs.image
print(carteAs._couleur)
print(carteAs._valeur)


