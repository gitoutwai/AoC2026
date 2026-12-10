# AoC 2026 - Day 5
# Desc

# Load

"""
    [A]:appends A
    [*A]:multiplies value by A
    [/A]:divides by A
    [A->B]:changes all A to B
    [oct]:octal representation
    [bksp]:deletes rightmost value
"""

# print(oct(123)[2:])
from math import floor
import sys

sys.setrecursionlimit(20000)

def tryInteger(val):
    try:
        int(val)
    except:
        return False

    return True

def operation(command, value):
    if tryInteger(command):
        value += command
    elif "*" in command:
        value = str(int(value)*int(command[1:]))
    elif "/" in command:
        value = str(floor(int(value)/int(command[1:])))
    elif "->" in command:
        value = value.replace(command[0],command[-1])
    elif command == "oct":
        value = oct(int(value))[2:]
    elif command == "bksp":
        value = value[:-1]
        if len(value) == 0:
            value = "0"

    return value

"""
def getCombinations(commands:list, combinations:list):
    tempNewCommands = commands.copy()
    if tempNewCommands:
        combinations.append(tempNewCommands[0])
        tempNewCommands.pop(0)
        return getCombinations(tempNewCommands, combinations)
    else:
        return combinations

"""

def part1():
    values = {0}
    for command1 in commands:
        for command2 in commands:
            for command3 in commands:
                combination = [command1, command2, command3]
                value = "0"
                for command in combination:
                    value = operation(command, value)

                values.add(int(value))

    return values

def checkOver(value, commands, values:set):
    for command in commands:
        tempVal = operation(command, value)
        if int(tempVal) <= 9999 and int(tempVal) >= 0:
            if int(tempVal) not in values:
                values.add(int(tempVal))
                checkOver(tempVal,commands,values)

def part2():
    values = {0}
    value = "0"
    checkOver(value, commands,values)
    return values

with open("data.txt") as data_file:
    for line_i, line in enumerate(data_file):
        line = line.strip()
        # line = "[9] [*9] [/2] [1->9] [oct] [bksp]"

        # commands init
        commands = line.split(" ")

        for i, command in enumerate(commands):
            commands[i] = command[1:-1]
        commands.append("")
        # print(commands)
        
        # part 1
        NumSum1 = 0
        for val in part1():
            NumSum1 += val

        print(NumSum1)

        # part 2
        NumSum2 = 0
        print(part2())
        print(sum(part2()))

"""
if len(str(int(value))) > 4:
    if tryInteger(command):
        value = value[:-1]
    elif "*" in command:
        value = str(int(value)/int(command[1:]))
    elif command == "oct":
        value = str(int(value,8))

        values[int(value)] = combination
"""