from save_file_parser import SaveFileParser
import deck_analysis
def main():
    saveParser = SaveFileParser()
    save = saveParser.parseSave()
    print(deck_analysis.deckLightAnalysis(save))
    print("----")
    print(deck_analysis.deckLightAnalysis(save, isEclipse=True))






if __name__ == '__main__':
    main()


