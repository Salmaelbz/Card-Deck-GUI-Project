from appJar import gui

from card import Carte
from deck import Deck
from random import choice  # pour les choix aléatoires


def partagerCartes():
    deck1 = Deck()
    deck2 = Deck()
    tour = 0
    couleurs = [Carte.PIQUE, Carte.CARREAU, Carte.COEUR, Carte.TREFLE]
    valeurs = [
        [i for i in range(1, 14)],
        [i for i in range(1, 14)],
        [i for i in range(1, 14)],
        [i for i in range(1, 14)],
    ]

    colorInt = [0, 1, 2, 3]

    while len(colorInt) != 0:
        c = choice(colorInt)
        v = choice(valeurs[c])

        if tour == 0:
            deck1.ajoute(Carte(v, couleurs[c]))
            tour = 1
        else:
            deck2.ajoute(Carte(v, couleurs[c]))
            tour = 0

        valeurs[c].remove(v)

        if len(valeurs[c]) == 0:
            colorInt.remove(c)

    return deck1, deck2


def comparer(c1, c2):
    if c1 and c2:
        if c1 == c2:
            return "="
        if c1 > c2:
            return ">"
        return "<"
    return "<>"


# On partage les cartes
deck1, deck2 = partagerCartes()


tour = "Joueur 1"
resultat_comparaison = comparer(deck1.voir(), deck2.voir())


app = gui()


def jouer():
    global tour
    if tour == "Joueur 1":
        c = deck1.voir()
        if c:
            deck1.supprime()
            app.setImage("Coup_j1", c.image())
        else:
            app.setImage("Coup_j1", "resources/empty.gif")
        tour = "Joueur 2"
        app.setLabel("Nb_cards_j1", "{} carte(s)".format(deck1.nombre()))

    else:
        c = deck2.voir()
        if c:
            deck2.supprime()
            app.setImage("Coup_j2", c.image())
        else:
            app.setImage("Coup_j2", "resources/empty.gif")
        tour = "Joueur 1"
        app.setLabel("Nb_cards_j2", "{} carte(s)".format(deck2.nombre()))

    resultat_comparaison = comparer(deck1.voir(), deck2.voir())
    app.setLabel("compa", resultat_comparaison)
    app.setLabel("tour", "Tour de {}".format(tour))


app.addLabel("J1", "Joueur 1", 0, 0)
app.addLabel("J2", "Joueur 2", 0, 4)

app.addImage(
    "Cartes_j1",
    "resources/Aluette_card_deck_-_Grimaud_-_1858-1890_-_Back_side.gif",
    1,
    0,
)
app.addImage(
    "Cartes_j2",
    "resources/Aluette_card_deck_-_Grimaud_-_1858-1890_-_Back_side.gif",
    1,
    4,
)

app.addLabel("Nb_cards_j1", "{} carte(s)".format(deck1.nombre()), 2, 0)
app.addLabel("Nb_cards_j2", "{} carte(s)".format(deck2.nombre()), 2, 4)

app.addImage("Coup_j1", "resources/empty.gif", 3, 0)
app.addLabel("compa", resultat_comparaison, 3, 2)
app.addImage("Coup_j2", "resources/empty.gif", 3, 4)


app.addLabel("tour", "Tour de {}".format(tour), 4, 1)
app.addButton("jouer", jouer, 4, 3)


app.go()
