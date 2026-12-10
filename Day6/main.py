# AoC 2026 - Day 6
# Desc

# Load

# Find all connections of lights using sets
# Lights with only two or three connections must be outer ring. Move into a separate set named outer ring
# Loop through all lights and the one that is not inside the outer ring must be in second most ring
# Continuing looping through all lights in the second most outer ring and find the light that is not inside the second most outer ring nor the outermost ring. Place into a third outermost ring.

connections = {}
with open("data.txt") as data_file:
    for line_i, line in enumerate(data_file):
        line = line.strip()
        line = line.split("-")
        line[1] = line[1].split(",")
        for next in line[1]:
            if line[0] not in connections:
                connections[line[0]] = {next}
            else:
                connections[line[0]].add(next)

            if next not in connections:
                connections[next] = {line[0]}
            else:
                connections[next].add(line[0])

print(connections)
        # Pt. 1

def getRidOfOuterRing():
    rings = []
    for light in connections:
        if len(connections[light]) == 2:
            rings.append(light)
            print("corner", light)
        elif len(connections[light]) == 3:
            rings.append(light)
            print("outer ring", light)

    for light in connections:
        for connectedLights in connections[light]:
            if connectedLights in rings:
                connections[light].remove(connectedLights)

while len(connect)

def checkOdd(rings:list):
    for ring in rings:
        for number in ring:
            pass

def part1():
    pass
        # Pt. 2