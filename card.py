class Carte:
    PIQUE = "spade"
    COEUR = "heart"
    CARREAU = "diamond"
    TREFLE = "club"

    def __init__(self, valeur, couleur):
        self._valeur = valeur
        self._couleur = couleur

    def image(self):
        return (
            "resources/Playing_card_"
            + self._couleur
            + "_"
            + str(self._valeur)
            + ".gif"
        )

    def __eq__(self, autre_carte):
        return self._valeur == autre_carte._valeur

    def __gt__(self, autre_carte):
        if autre_carte._valeur == 1:
            return False
        if self._valeur == 1:
            return True
        return self._valeur > autre_carte._valeur

    def __lt__(self, autre_carte):
        if self._valeur == 1:
            return False
        if autre_carte._valeur == 1:
            return True
        return self._valeur < autre_carte._valeur
