# AoC 2026 - Day 4
# Desc

# Load
codes = []
with open("data.txt") as data_file:
    for line_i, line in enumerate(data_file):
        line = line.strip()
        codes.append(line)

        # Pt. 1
    def PosFind(code:str):
        characters = {}
        for index, char in enumerate(code):
            if char != "?":
                if char not in characters:
                    characters[char] = [index]
                else:
                    characters[char].append(index)

        return characters

    def findPattern(positions:dict):
        possibleMultiples = {}

        for charA in positions:
            for charB in positions:
                if charA != charB:
                    listPosA = positions[charA]
                    listPosB = positions[charB]
                    for indexA in listPosA[1:]:
                        multiple = indexA - listPosA[0]


                        for indexB in listPosB:
                            collision = False
                            if indexA < indexB:
                                if (indexB-indexA) % multiple == 0:
                                    collision = True

                                if not collision:
                                    if charA not in possibleMultiples:
                                        possibleMultiples[charA] = [multiple]
                                    else:
                                        possibleMultiples[charA].append(multiple)

        return possibleMultiples
                                
    def compareMethod():
        pass
    
    def pt1():
        numOfCode = 0
        for code in codes:
            positions = PosFind(code)
            if len(positions) == 1 or len(positions) == 0:
                numOfCode += 1
            else:
                print(findPattern(positions))

    pt1()

        # Pt. 2