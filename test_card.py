from card import Carte # j'importe la classe Carte qui se trouve dans le fichier card.py pour pouvoir l'utiliser

carteAs = Carte(2, Carte.PIQUE)


##Test __eg__,__gt__,__lt___
c2=Carte(4,Carte.CARREAU)

print(carteAs < c2)

print(carteAs.image())