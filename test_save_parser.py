import unittest
from pips import Pip
from light import Light
import deck_analysis
class TestSaveParser(unittest.TestCase):
    
    def testGetInverse(self):
        darken = Pip.Darken
        lighten = Pip.Lighten
        dark = Pip.Dark
        light = Pip.Light
        self.assertEqual(darken, lighten.getInverse())
        self.assertEqual(dark, light.getInverse())

    def testLightParsing(self):

        #basic phrase testing
        phrase = [Pip.Dark, Pip.Empty, Pip.Empty, Pip.Empty, Pip.Empty]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.DIM, [""], isEclipse = False), Light.DARK)

        phrase = [Pip.Lighten, Pip.Empty, Pip.Empty, Pip.Empty, Pip.Empty]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.DIM, [""], isEclipse = False), Light.LIGHT)

        #lock testing
        phrase = [Pip.Dark, Pip.Lock, Pip.Lighten, Pip.Empty, Pip.Empty]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.LIGHT, [""], isEclipse = False), Light.DARK)

        phrase = [Pip.Dark, Pip.Lock, Pip.Darken, Pip.Lighten, Pip.Empty]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.LIGHT, [""], isEclipse = False), Light.DIM)

    def testEclipseLightParsing(self):
        #eclipse tests
        phrase = [Pip.Dark, Pip.Lighten, Pip.Lighten, Pip.Lock, Pip.Lighten]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.LIGHT, [""], isEclipse = True), Light.DARK)

        phrase = [Pip.Dark, Pip.Lighten, Pip.Lighten, Pip.Lock, Pip.Lighten]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.LIGHT, [""], isEclipse = True), Light.LIGHT)            


def main():
    pass

if (__name__ == "__main__"):
    main()

