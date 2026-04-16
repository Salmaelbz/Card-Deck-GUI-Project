from appJar import gui

from card import Carte
from deck import Deck


def comparer(c1, c2):
    if c1 and c2:
        if c1 == c2:
            return "="
        if c1 > c2:
            return ">"
        return "<"
    return "<>"


# Je crée les deux decks
deck1 = Deck()
deck2 = Deck()

resultat_comparaison = comparer(deck1.voir(), deck2.voir())

app = gui()

app.addLabelOptionBox(
    "Couleur",
    ["\u2660", "\u2665", "\u2666", "\u2663"],
    0,
    0,
)
app.addLabelOptionBox(
    "Caleur",
    [str(i) for i in range(1, 14)],
    1,
    0,
)


def on_click1(button):
    # Add the selected card to deck1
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

    # Display the top card
    if deck1.nombre() == 1:
        app.setImage("Carte_image1", deck1.image())

    # Update comparison
    resultat_comparaison = comparer(deck1.voir(), deck2.voir())
    app.setLabel("compa", resultat_comparaison)


def on_click2(button):
    if deck1.nombre() > 0:
        card = deck1.voir()  # retrieve top card
        deck1.supprime()  # remove it from deck1
        deck2.ajoute(card)  # add it to deck2

        # Update display
        print(deck1.image())
        app.setImage("Carte_image1", deck1.image())
        if deck2.nombre() == 1:
            app.setImage("Carte_image2", deck2.image())
    else:
        app.infoBox("Erreur", "Deck1 est vide")

    # Update comparison
    resultat_comparaison = comparer(deck1.voir(), deck2.voir())
    app.setLabel("compa", resultat_comparaison)


def on_click3(button):
    app.infoBox(
        "Nombre de cartes",
        "Deck 1 : {} cartes.\nDeck 2 : {} cartes.".format(
            deck1.nombre(), deck2.nombre()
        ),
    )


# Button to add a card to deck1
# Click executes on_click1
app.addButton("Ajouter carte à deck1", on_click1, 2, 0, 2)

# Button to move a card from deck1 to deck2
# Click executes on_click2
app.addButton("Passer carte de deck1 à deck2", on_click2, 3, 0, 2)

# Display the number of cards in each deck
# Click executes on_click3
app.addButton("Nombre de cartes dans chaque deck", on_click3, 4, 0, 2)

# I create two images to display the two decks in the game window
app.addImage("Carte_image1", "resources/empty.gif", 5, 0)

# For comparison
app.addLabel("compa", resultat_comparaison, 5, 2)

app.addImage("Carte_image2", "resources/empty.gif", 5, 4)

app.go()
