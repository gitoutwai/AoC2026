# AoC 2026 - Day 3
# Desc

# Load
mapGrid = []
with open("data.txt") as data_file:
    for line_i, line in enumerate(data_file):
        line = line.strip()
        mapGrid.append(line)
        # Pt. 1

    def SquareSearch(mapGrid:list):
        squaresNum = 0
        for y, row in enumerate(mapGrid):
            
            for index, x in enumerate(row):
                if x == "#":
                    for i, nextTree in enumerate(row[index:]):
                        if nextTree == "#":
                            distance = i
                            try:
                                if mapGrid[y+distance][index] == "#" and mapGrid[y+distance][index+distance] == "#" and distance != 0:
                                    squaresNum += 1
                            except IndexError:
                                pass

        return squaresNum

    normalSquares = SquareSearch(mapGrid)
    print(normalSquares)

        # Pt. 2
    
    def nextFind(currentx:int, currenty:int, changex:int, changey:int, grid:list):
        if currentx+changex >= 0 and currenty+changey >= 0:
            if grid[currenty+changey][currentx+changex] == "#":
                return True
        
        return False

    def rotationSearch(mapGrid:list):
        rotatedSquare = 0
        for y, row in enumerate(mapGrid):
            for index, x in enumerate(row):
                if x == "#":
                    for distancey, nextRow in enumerate(mapGrid[y:]):
                        for distancex, nextTree in enumerate(nextRow[index:]):
                            try:
                                if nextTree == "#" and distancey != 0 and distancex != 0:
                                    indexxnew = index + distancex
                                    indexynew = y + distancey
                                    if nextFind(indexxnew,indexynew, -distancey, distancex, mapGrid):
                                        if nextFind(indexxnew-distancey, indexynew+distancex, -distancex, -distancey, mapGrid):
                                            rotatedSquare += 1
                            except IndexError:
                                pass

        return rotatedSquare

    """mapGrid = ["....#..",
               ".......",
               "#......",
               ".......",
               "......#",
               ".......",
               "..#...."]"""
    
    rotatedSquares = rotationSearch(mapGrid)

    print(rotatedSquares+normalSquares)