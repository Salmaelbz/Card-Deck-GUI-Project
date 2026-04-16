
from appJar import gui

from card import Carte
from deck import Deck

#Je crée les deux decks
deck1 = Deck()
deck2 = Deck()


app = gui()


app.addLabelOptionBox("Couleur", ["\u2660", "\u2665", "\u2666", "\u2663"], 0, 0)
app.addLabelOptionBox("Caleur", [str(i) for i in range(1, 14)], 1, 0)


def on_click1(button): ##Dans cette fonction j'atoute la carte selectionnée a deck1
    couleur = app.getOptionBox("Couleur")
    valeur = app.getOptionBox("Caleur")
    if couleur == "\u2660":
        deck1.ajoute(Carte(int(valeur), Carte.PIQUE))
    elif couleur == "\u2665":
        deck1.ajoute(Carte(int(valeur), Carte.COEUR))
    elif couleur == "\u2666":
        deck1.ajoute(Carte(int(valeur), Carte.CARREAU))
    elif couleur == "\u2663":
        deck1.ajoute(Carte(int(valeur), Carte.TREFLE))

    #J'affiche la carte de dessus
    if deck1.nombre()==1:
        app.setImage("Carte_image1", deck1.image())
    
    
def on_click2(button):
    if deck1.nombre() > 0 :
        card = deck1.voir() # recupère la carte de dessus
        deck1.supprime() # l'enleve dans deck1
        deck2.ajoute(card) # la mets dans deck2

        #Mise à jour de l'affichage
        app.setImage("Carte_image1", deck1.image())
        if deck2.nombre()==1:
            app.setImage("Carte_image2", deck2.image())
    else:
        app.infoBox("Erreur","Deck1 est vide")



def on_click3(button):
    app.infoBox("Nombre de cartes","Deck 1 : {} cartes.\nDeck 2 : {} cartes.".format(deck1.nombre(),deck2.nombre()))


# Bouton pour ajour carte à deck 1
# un click sur ce bouton excecute la fonction on_click1
app.addButton("Ajouter carte à deck1", on_click1, 2, 0, 2)



#Bouton permettant de passer une carte du premier au second deck.
# un click sur ce bouton excecute la fonction on_click2
app.addButton("Passer carte de deck1 à deck2", on_click2, 3, 0, 2)


#Afficher le nombre de cartes des decks
#Excecute la fonction on_click3
app.addButton("Nombre de cartes dans chaque deck", on_click3, 4, 0, 2)


#J'e crée deux image pour l'affiche des deux deck sur la fenetre de jeu
app.addImage("Carte_image1", "resources/empty.gif", 5, 0)
app.addImage("Carte_image2", "resources/empty.gif", 5, 4)

app.go()