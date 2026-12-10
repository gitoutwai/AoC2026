# AoC 2026 - Day 7
# Desc

# Load

# Stack of location instructions?

# Split instructions
instructions = []
with open("data.txt") as data_file:
    for line_i, line in enumerate(data_file):
        line = line.strip()
        line = line.split(" ")
        instructions.append(line)

# print(instructions)

# Pt. 1

# Create lookup table for instructions that are x is ... of ... so that can trace the next position.

# SOME POSITIONS ONLY EXIST AS ... is ... of x!???
InstructionPositions = {}
for index, instruction in enumerate(instructions):
    if instruction[0] in InstructionPositions:
        InstructionPositions[instruction[0]].append(index)
    else:
        InstructionPositions[instruction[0]] = [index]

# print(InstructionPositions)

# Cycle through instructions.
# Create a dict of locations.
# If locations defined in command, fill in the value for that key.
# If not, look at the keyword and origins of the point.
# If between then checks the origins of the point, take first one and try to trace its origin through the instructions if doesn't exist in position table then look at second one then return the position in the dict.

def isFrom(stack:list, instruction:list, instructions:list, lookupTable:dict, positions:dict, reverseChecking:list):
    nextPos = instruction[-1]
    stack.append(instruction[2])
    # print(lookupTable[nextPos])
    if nextPos in positions: # If the next position already exists, give its coordinates back
        return positions[nextPos]
    elif nextPos in lookupTable: # If the next position is in the command look up table, give that
        nextPosIndex = lookupTable[nextPos][0]
        nextInstruction = instructions[nextPosIndex]
        checker(nextInstruction, positions)
    else:
        reverseChecking.append(nextPos)
        return False
    

def isBetween(stack1, stack2):
    pass

def checker(instruction:list, positions:dict):
    if "at" in instruction:
        positions[instruction[0]] = instruction[-1]
        return instruction[-1]
    elif "from" in instruction:
        pass
    elif "between" in instruction:
        stack1 = []
        stack2 = []
        position1 = instruction[-3]
        position2 = instruction[-1]

positions = {}
CheckReversed = []

def part1():
    for instruction in instructions:
        stackFrom = []
        stackBetween1 = []
        stackBetween2 = []
        if "at" in instruction:
            positions[instruction[0]] = instruction[-1]
        elif "from" in instruction:
            nextPos = isFrom(stackFrom, instruction, instructions, InstructionPositions, positions, CheckReversed)
            print(nextPos)
        elif "between" in instruction:
            position1 = instruction[-3]
            position2 = instruction[-1]

        # print(stackFrom)

part1()

print(CheckReversed)

# print(positions)

# Pt. 2