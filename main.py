import copy, random, sys, time
#this is how big the frame will be in the terminal
WIDTH = 79 
HEIGHT = 30

ALIVE = '+'
DEAD = ' '


#first we create an empty dictionary that holds the state of cells
#each value is either alive(+) or dead( )
#we then loop through each colum and row, which scans the entire grid
#we changed it so each cordinate has a 9% chance of spawning as alive
#then we check each cord to determine if a cord is alive or dead.
nextCells = {}
for x in range(WIDTH):
    for y in range(HEIGHT):
        if random.randint(0, 100) <= 8:
            nextCells[(x, y)] = ALIVE
        else:
            nextCells[(x, y)] = DEAD


#this is our main infinite loop
#each loop is a single frame in the terminal
#you can stop it with control c
#the print line prints 50 new spots on the grid, which basically clear the screen
#we copy cells into a variable called 'cells' 
#the code makes sure that previous cells and the next generated cells are different variables
#then the code loops throught both the x and y axis and prints the cells
while True:
    print('\n' * 50)
    cells = copy.deepcopy(nextCells)
    for y in range(HEIGHT):
        for x in range(WIDTH):
            print(cells[(x, y)], end='')
            #the print below moves the loop to the next line
        print()
    print('Press Cntrl-C to quit.')

#first we find positions of the cells around specific cells
#then we count how many cells are alive
#the variable numNeighbors calculates this
#we have 8 possible neighbors, think of a 9x9 grid with the alive cell in the center
#then how ever many cells are alive, are stored in the variable
    for x in range(WIDTH):
        for y in range(HEIGHT):
            left  = (x - 1) % WIDTH
            right = (x + 1) % WIDTH
            above = (y - 1) % HEIGHT
            below = (y + 1) % HEIGHT

            numNeighbors = 0
            if cells[(left, above)] == ALIVE:
                numNeighbors += 1
            if cells[(x, above)] == ALIVE:
                numNeighbors += 1
            if cells[(right, above)] == ALIVE:
                numNeighbors += 1
            if cells[(left, y)] == ALIVE:
                numNeighbors += 1
            if cells[(right, y)] == ALIVE:
                numNeighbors += 1
            if cells[(left, below)] == ALIVE:
                numNeighbors += 1
            if cells[(x, below)] == ALIVE:
                numNeighbors += 1
            if cells[(right, below)] == ALIVE:
                numNeighbors += 1

#this is where if a cell is surrounded by excactly 2 or 3 alive neighbors, then it survives till next frame
#if a cell is considered dead but has 3 alive cells next to it, it would then come back to alive state
#then anything other than these 2 conditions, the cell becomes dead
#we use nextCells because it stores the cells for the next 'generation'
#the 'cells' is for the current generation
#changing the number of alive or dead neighbors drastically changes how the program is viewed.
#it is an easy program to change and visualize how simple changes can change the whole program.
            if cells[(x, y)] == ALIVE and (numNeighbors == 2
                or numNeighbors == 3):
                    nextCells[(x, y)] = ALIVE
            elif cells[(x, y)] == DEAD and numNeighbors == 3:
                nextCells[(x, y)] = ALIVE
            else:
                nextCells[(x, y)] = DEAD
#this calculates how often the frames appear. every .4 seconds
    try:
        time.sleep(0.4)
    except KeyboardInterrupt:
        sys.exit()