
### creating space

import random as rdm

choices = [0,0,0, 1, 2]
nSpace = 5

def randomSpaceFiller (choices):
    space = []
    for i in range(nSpace):
        row = []
        for j in range(nSpace):
            row.append(rdm.choice(choices))
        space.append(row)
    return space



def printSpace(space):
    for row in space:
        print(row)
        
      
def moveBotUp(space, botpos):
    x, y = botpos
    space[y][x] = 0
    yNew = y - 1
    space[yNew][x] = 3
    botpos = (x, yNew)
    return space, botpos

def moveBotDown(space, botpos):
    x, y = botpos
    space[y][x] = 0
    yNew = y + 1
    space[yNew][x] = 3
    botpos = (x, yNew)
    return space, botpos

def moveBotLeft(space, botpos):
    x, y = botpos
    space[y][x] = 0
    xNew = x - 1
    space[y][xNew] = 3
    botpos = (xNew, y)
    return space, botpos

def moveBotRight(space, botpos):
    x, y = botpos
    space[y][x] = 0
    xNew = x + 1
    space[y][xNew] = 3
    botpos = (xNew, y)
    return space, botpos


def botClean(space, botPos):
    x, y = botPos
    if space[y][x] == 1:
        space[y][x] = 0
    return space


space = randomSpaceFiller(choices)


### how many from random gen?
def count_dirty(space):
    return sum(1 for row in space for cell in row if cell == 1)


def get_valid_moves(space, botpos):
    x, y = botpos
    moves = []
    if y > 0 and space[y-1][x] != 2:
        moves.append(1)  # up
    if y < nSpace - 1 and space[y+1][x] != 2:
        moves.append(2)  # down
    if x > 0 and space[y][x-1] != 2:
        moves.append(3)  # left
    if x < nSpace - 1 and space[y][x+1] != 2:
        moves.append(4)  # right
    return moves


def reflexes(space, botpos, max_steps=1000):
    steps = 0
    print("Starting random cleaning. Dirty cells:", count_dirty(space))
    while count_dirty(space) > 0 and steps < max_steps:
        x, y = botpos
        
        ### clean dirty
        if space[y][x] == 1:
            space = botClean(space, botpos)
            printSpace(space)
            print("\n")
            steps += 1
            continue

        moves = get_valid_moves(space, botpos)
        if not moves:
            print("No available moves (blocked). Stopping.")
            break

        direction = rdm.choice(moves)
        if direction == 1:
            space, botpos = moveBotUp(space, botpos)
        elif direction == 2:
            space, botpos = moveBotDown(space, botpos)
        elif direction == 3:
            space, botpos = moveBotLeft(space, botpos)
        elif direction == 4:
            space, botpos = moveBotRight(space, botpos)
            
        #state view
        printSpace(space)
        print("\n")
        steps += 1

    print(steps, "\n")
    if steps >= 1000:
        print("FAILED: Max steps reached.\n")
        print("Remaining dirty cells:", count_dirty(space), "\n")
        
        
    return space, botpos



### bot placement
botpos = (2,2)
space[botpos[1]][botpos[0]] = 3


print("\n\nGenerated Space:")
printSpace(space)
print("\n")

space, botpos = reflexes(space, botpos)

