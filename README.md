# Card Deck GUI Project

A Python card deck application with a graphical user interface built using `appJar`. This project includes card and deck classes, and three main scripts demonstrating card sharing, deck management, and gameplay comparison.

## Project Overview

- `card.py`: Defines the `Carte` class for playing cards.
- `deck.py`: Defines the `Deck` class to hold and manage cards.
- `main.py`: A simple card-sharing game between two players using image display.
- `main_carte.py`: A deck builder interface to add cards and move them between decks.
- `main_comparaison.py`: A comparison interface that shows card values and updates the comparison result.
- `resources/`: Contains card images, a back side image, and an empty card placeholder.

## Features

- Play a basic card-sharing game between two players.
- Display card images for the top card of each deck.
- Show remaining card counts.
- Transfer cards between decks.
- Compare cards visually.

## Requirements

- Python 3.x
- `appJar` library

Install dependencies:

```bash
pip install appjar
```

## Run the Application

Open a terminal in the project folder and run one of the following:

```bash
python main.py
python main_carte.py
python main_comparaison.py
```

## Mockup

The application uses a simple GUI layout with the following areas:

1. Player headers at the top (`Player 1`, `Player 2`).
2. Card back images to represent the decks.
3. Current card display areas for each player.
4. A comparison label between the two play areas.
5. Controls at the bottom to play, add, or move cards.

The mockup design is intended to be clear and easy to use, with image previews and dynamic count updates.

## Proof Screenshots

This repository includes a folder for proof screenshots:

- `proof_screenshots/`: Add screenshots of the running application here.

Place any captured screens in `proof_screenshots/` so they can be shared on your GitHub page.

## Repository Structure

- `card.py`
- `deck.py`
- `main.py`
- `main_carte.py`
- `main_comparaison.py`
- `test_card.py`
- `test_card3.py`
- `test_deck.py`
- `resources/`
- `proof_screenshots/`

## Notes

- The code uses French class names and comments, but the README and repository documentation are in English for GitHub publishing.
- The `resources/` folder contains image assets used by the application.
