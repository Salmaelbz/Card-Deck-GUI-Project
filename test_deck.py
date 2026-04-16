from card import Carte # j'importe la classe Carte qui se trouve dans le fichier card.py pour pouvoir l'utiliser
from deck import Deck # importation de Deck de deck.py

deck1=Deck() # je crée un deck

deck1.ajoute(Carte(1,Carte.PIQUE)) # j'ai ajouté as de pique au deck
deck1.ajoute(Carte(7,Carte.CARREAU)) # j'ai ajouté carreau 7
print(deck1.nombre())  # ca doit afficher 2

card=deck1.voir() #je recupère la carte du dessus
print(deck1.image()) # j'affine le nom de l'image correspondant

deck1.supprime() # je supprime la carte de dessus

print(deck1.nombre()) #je consulte encore le nombre d'éléments pour voir que c'est bien supprimé : ca doit afficher 1
print(deck1.image()) #je consulte encore le nombre d'éléments pour voir que c'est bien supprimé : ca doit afficher 1


## Vous pouvez faire d'autres tests 