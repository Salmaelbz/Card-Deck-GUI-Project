
class Deck:
    def __init__(self):
        self.cartes = []

    def ajoute(self,carte):
        self.cartes.append(carte)

    def supprime(self):
        del self.cartes[0] # je supprime la carte à l'indixe 0 

    def nombre(self):
        return len(self.cartes)

    def voir(self):      # je retourne la 1ère carte si le deck n'est pas vide
        if self.nombre() != 0 :
            return self.cartes[0]
        else:
            return None

    #Pour afficher la carte du dessus du deck, vous créerez une méthode image à deck qui rendra l’image de la carte sur le dessus du deck. 
    def image(self):
        if self.nombre() != 0 :
            return self.voir().image()
        else:
            return "resources/empty.gif"
        