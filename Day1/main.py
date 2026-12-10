# AoC 2026 - Day 1
# Desc
data = []
# Load
with open("data.txt") as data_file:
    for line_i, line in enumerate(data_file):
        line = line.strip()
        data.append(line)

        # Pt. 1
    def count(data:list):
        unique = {}
        for val in data:
            if val not in unique:
                unique[val] = 1
            else:
                unique[val] += 1

        return unique

    def sortingDict(unique:dict):
        valsOrder = list(unique.keys())
        sorted = False

        while not sorted:
            sorted = True
            for index, val in enumerate(valsOrder):
                if index > 0:
                    freqCurrent = unique[val]
                    freqAbove = unique[valsOrder[index-1]]
                    if freqCurrent > freqAbove:
                        sorted = False
                        tempAbove = valsOrder[index-1]
                        valsOrder[index-1] = val
                        valsOrder[index] = tempAbove

        return valsOrder

    def test(unique:dict, freq:int):
        for val in unique:
            if unique[val] == freq:
                print(val)

    def pt1try1():
        uniqueVals = count(data)
        uniqueVals.items()
        sortedVals = sortingDict(uniqueVals)
        print(int(sortedVals[0])*int(sortedVals[1])*int(sortedVals[2]))
        # print(type(sortedVals))

    pt1try1()

        # Pt. 2
    
    def pt2try1():
        uniqueVals = count(data)
        uniqueVals.items()
        sortedVals = sortingDict(uniqueVals)
        print(int(sortedVals[-1])*int(sortedVals[-2])*int(sortedVals[-3]))
        # print(type(sortedVals))
    
    pt2try1()