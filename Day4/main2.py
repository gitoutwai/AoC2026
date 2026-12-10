# AoC 2026 - Day 4
# Desc

# Load

def compareStrings(pattern:str, strB:str): #v?v ?b?
        match = True
        pattern = list(pattern)
        for indexB, charB in enumerate(strB):
            if charB != pattern[indexB] and charB != "?" and pattern[indexB] != "?":
                match = False

        return match

def patternMod(pattern:str, strB:str):
    pattern = list(pattern)
    for indexB, charB in enumerate(strB):
        if pattern[indexB] == "?" and charB != "?":
            pattern[indexB] = charB

    return "".join(pattern)

def checkPattern(line:str):
    for length in range(1, len(line)+1):
        repeatingPattern = line[:length]
        # print(repeatingPattern)
        # found = True

        # while found:
        found = True
        for i in range(length,len(line), length):
            section = line[i:i+length]
            # print(section)

            if found:
                if section != repeatingPattern:
                    found = compareStrings(repeatingPattern, section)
                    repeatingPattern = patternMod(repeatingPattern, section)
                else:
                    cutPattern = repeatingPattern[:len(section)]
                    found = compareStrings(cutPattern, section)

        if found:
            # print(length)
            return length

lengthPart1 = 0
part2 = ""
with open("data.txt") as data_file:
    for line_i, line in enumerate(data_file):
        line = line.strip()

        lengthPart1 += checkPattern(line)

        part2 += line

print(lengthPart1)
print(checkPattern(part2))