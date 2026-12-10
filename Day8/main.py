# AoC 2026 - Day 8
# Desc

# Load
password = "smqnhbjc"
start = 1531
length = 16

# password = "abcde"
# start = 60
# length = 8

# with open("data.txt") as data_file:
    # for line_i, line in enumerate(data_file):
    #     line = line.strip()
        
        # Pt. 1
# lengthNeeded = start + length + 1

def addPassword(seed:str, start:int, length:int):
    password = seed
    i = 0
    y = 1
    counter = 1
    while len(password) < (start + length + 1):
        nextPassword = password[i:y]
        nextPassword = nextPassword[::-1]
        password += nextPassword
        i += 1
        counter += 1
        y = i + counter

    # print(len(password))
    return password[start-1:start + length-1]

passwordNeeded = addPassword(password, start, length)
# print(passwordNeeded)

        # Pt. 2

def findPassInfo(start:int, length:int, seed):
    endPos = start + length
    step = 1
    startLength = len(seed)

    while startLength < endPos:
        startLength += step
        step += 1

    step -= 1
    startLength -= step

    return (startLength, step)

PassInfo = findPassInfo(start+100000000000000, length, password)
print(PassInfo[0]-100000000000000-start)
print(PassInfo)