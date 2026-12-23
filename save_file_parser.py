#standard packages
from pathlib import Path

#local packages
from savefile import SaveFile
from deck_analysis import deckLightAnalysis
from deck_parser import DeckParser
from artifact_parser import ArtifactParser
from parser import Parser



class SaveFileParser(Parser):

    def parseSave(self, *path: Path):
        """
        Uses the Path to the user's save to get their save as a string, then passes that string to the parser

        Args: 
            *path (Path): Path to the player's savefile. When not provided, the program assumes the save is in current directory

        Returns:
            save (SaveFile): Object containing the player's current save including their name, deck, and artifacts.
        """
        if path:    
            workspaceFolder = path[0]
        
        workspaceFolder = Path(__file__).resolve().parent
        saveDirectory = str(workspaceFolder) + r"\savedata"

        playerText = self.saveFileStringExtracter(saveDirectory)
        save = self.parsePlayerText(playerText)
        return save

    def saveFileStringExtracter(self, savePath):
        """extracts savefile as a String"""
        with open(savePath, encoding="utf8") as f:
            playerText = f.read()
            return playerText
        
    
    
    def parsePlayerText(self, playerText):
        """
        This function manages parsing of the save file and ensures it occurs in the proper order

        The reason order matters is the following. Dimwood savefile's are encoded in hexidecimal 
        and can be decoded using the directions found in 'Run History Parsing Guide (fixed).txt'
        This encoding necessitates sequential parsing (ex: parsing artifacts should occur before parsing cards)
        

        Args:
            playerText (str): the text contained in savefile.txt in string form

        Returns:
            save (SaveFile): Object containing the player's current save including their name, deck, and artifacts.
        """
        index = playerText.find("--player")
        playerText = playerText[index+9:] #everything before and including "\n--player" is junk data for us ^^

        nameLength, playerText = self.splitAtNAsInt(playerText,2)
        name, playerText = self.splitAtN(playerText, nameLength)
        
        playerText = playerText[176:] # subject to change, ink told me this length of garbage bytes to ignore

        
        artifactParser = ArtifactParser()
        artifacts, playerText = artifactParser.parseArtifacts(playerText)


        deckParser = DeckParser()
        deck = deckParser.parseDeck(playerText)
        
        save = SaveFile(name, deck, artifacts)
        return save




#fun fact, this is basically just a very complex push down automota ^^ which means that Dimwood save files are CFGs :p