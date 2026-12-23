import math
def warnings(lightMatrix: list[list[int]], numCards: int):
        minExpected = math.floor(numCards / 5) + 1
        if( lightMatrix[0][1] + lightMatrix[0][2] < minExpected):
            print(f"Your deck has only {lightMatrix[0][1] + lightMatrix[0][2]} bright exits in {numCards}")
        if( lightMatrix[1][0] + lightMatrix[1][2] < minExpected):
            print(f"Your deck has only {lightMatrix[1][0] + lightMatrix[1][2]} dim exits in {numCards}")
        if( lightMatrix[2][0] + lightMatrix[2][1] < minExpected):
            print(f"Your deck has only {lightMatrix[2][0] + lightMatrix[2][1]} dark exits in {numCards}")
