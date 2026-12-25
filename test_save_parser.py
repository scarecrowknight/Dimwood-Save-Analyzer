import unittest
from pips import Pip
from light import Light
import deck_analysis
from pathlib import Path
from save_file_parser import SaveFileParser

class TestSaveParser(unittest.TestCase):
    
    def testGetInverse(self):
        darken = Pip.Darken
        lighten = Pip.Lighten
        dark = Pip.Dark
        light = Pip.Light
        self.assertEqual(darken, lighten.getInverse())
        self.assertEqual(dark, light.getInverse())

    def testLightParsing(self):

        phrase = [Pip.Dark, Pip.Empty, Pip.Empty, Pip.Empty, Pip.Empty]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.DIM, [""], isEclipse = False), Light.DARK)

        phrase = [Pip.Lighten, Pip.Empty, Pip.Empty, Pip.Empty, Pip.Empty]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.DIM, [""], isEclipse = False), Light.LIGHT)

    def testLockParsing(self):

        phrase = [Pip.Dark, Pip.Lock, Pip.Lighten, Pip.Empty, Pip.Empty]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.LIGHT, [""], isEclipse = False), Light.DARK)

        phrase = [Pip.Dark, Pip.Lock, Pip.Darken, Pip.Lighten, Pip.Empty]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.LIGHT, [""], isEclipse = False), Light.DIM)

    def testEclipseLightParsing(self):

        phrase = [Pip.Dark, Pip.Lighten, Pip.Lighten, Pip.Lighten, Pip.Empty]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.LIGHT, [""], isEclipse = True), Light.DARK)

        phrase = [Pip.Dark, Pip.Lighten, Pip.Lighten, Pip.Lock, Pip.Lighten]
        self.assertEqual(deck_analysis.parseLight(phrase, Light.LIGHT, [""], isEclipse = True), Light.LIGHT)

    def testFullDeckAnalysis(self):
        projectDir = Path(__file__).resolve().parent

        #deck 1
        deck1Dir = projectDir / "test_suite" / "testSaveData1"
        self.assertIsInstance(deck1Dir,Path)
        lightMatrix = [[1,1,0],[1,0,1],[0,1,1]]
        saveParser = SaveFileParser()
        save = saveParser.parseSave(deck1Dir)
        self.assertEqual(lightMatrix,deck_analysis.deckLightAnalysis(save, printWarnings=True))

        #deck 2 (test deck parsing under eclipse conditions)
        deck2Dir = projectDir / "test_suite" / "testSaveData2"
        self.assertIsInstance(deck2Dir,Path)
        lightMatrix = [[2,1,1],[1,2,1],[1,1,2]]
        saveParser = SaveFileParser()
        save = saveParser.parseSave(deck2Dir)
        self.assertEqual(lightMatrix,deck_analysis.deckLightAnalysis(save, isEclipse=True, printWarnings=True))

        #deck 2 (test deck parsing under flourish conditions)
        deck3Dir = projectDir / "test_suite" / "testSaveData3"
        self.assertIsInstance(deck3Dir,Path)
        lightMatrix = [[2,1,1],[1,2,1],[1,1,2]]
        saveParser = SaveFileParser()
        save = saveParser.parseSave(deck3Dir)
        self.assertEqual(lightMatrix,deck_analysis.deckLightAnalysis(save, isEclipse=True, printWarnings=True))




if (__name__ == "__main__"):
    unittest.main()

