# AoC 2026 - Day 2
# Desc

# Load
positions = ["r","o","y","g","b","v"]
with open("data.txt") as data_file:
    for line_i, line in enumerate(data_file):
        line = line.strip()

        # Pt. 1
        def pt1(line:str):
            totalDist = 0
            index = 0
            for nextPos in line:
                found = False
                while not found:
                    index += 1
                    totalDist += 1
                    if index >= len(positions):
                        index = 0

                    if positions[index] == nextPos:
                        found = True

            print("final",totalDist)

        # pt1()        

        # Pt. 2
        def reorder(order:list):
            newOrder = []
            newOrder.append(order[0])
            for pos in range(len(order)-1, 0, -1):
                newOrder.append(order[pos])

            return newOrder

        def rearrange(line:str):
            # order = ["r","v","b","g","y","o"]
            order = reorder(positions)
            print(order)
            newInstruction = ""
            for i in order:
                freq = line.count(i)
                newInstruction += i*freq

            return newInstruction

        def pt2():
            newLine = rearrange(line)
            # print(newLine)
            pt1(newLine)

        # line = "vrvbvg"

        pt2()