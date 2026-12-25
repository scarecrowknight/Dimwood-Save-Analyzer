from pips import Pip

class Card:
    def __init__(self, name: str, pips: list[Pip]):
        self.name = name        
        self.phrases = list[list[Pip]]()
        # phrases[0] is always
        self.phrases.append(pips[:5])
        # phrases[1] is bright
        self.phrases.append(pips[5:10])
        # phrases[2] is dim
        self.phrases.append(pips[10:15])
        # phrases[3] is dark
        self.phrases.append(pips[15:20])

        #there are two main ways to go about saving the phrases:
        # 1) top to bottom as you read it in game.
        #   this is somewhat more intuitive, 
        #   but it leads to bright_phrase = phrases[light.BRIGHT.value + 1] which is a bit odd
        #
        # 2) in line with the light enums so that phrases[light.BRIGHT.value] = bright phrase
        #   this is probably less intuitive but it makes for easier coding. 

    def invert(self):
        for phrase in self.phrases:
            self.invertPhrase(phrase)

        # when a card is inverted the bright and dark phrases swap 
        self.phrases[1], self.phrases[3] = self.phrases[3], self.phrases[1]

    
    def invertPhrase(self, phrase: list[Pip]):
        for i in range(len(phrase)):
            phrase[i] = phrase[i].getInverse()
        
        
