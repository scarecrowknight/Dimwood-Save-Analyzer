from card import Card
import random

class Deck(list):
    def __init__(self, cards: list[Card] = list[Card]()):
        self.cards = cards
    def shuffle(self):
        random.shuffle(self)
        