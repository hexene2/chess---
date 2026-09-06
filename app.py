import pygame, os

pygame.init()

#preferences
sizeX , sizeY = 800, 400
fps = 30
blackColor = (0,0,0)
whiteColor = (255,255,255)
backColor = (0,255,255)
yourColor = 0 # 0 - black , 1 - white
noOfBlock = 8
boradsize = 300 
boardPoseX, boardPoseY = 200 , 0
assetsPath = "/assets"
board = [
    ["B","B","B","B","B","B","B","B",],
    ["B","B","B","B","B","B","B","B",],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    ["B","B","B","B","B","B","B","B",],
    ["B","B","B","B","B","B","B","B",]
]

# window2 = pygame.display.set_mode((400,100))
window = pygame.display.set_mode((sizeX,sizeY))

clock = pygame.time.Clock()
is_running = 1


def makeBoard(cords):
    diffX = cords[2]- cords[0]
    diffY = cords[3]- cords[1]
    blockSizeX = diffX // noOfBlock
    blockSizeY = diffY // noOfBlock
    xcord = 0
    while 1:
        ycord = 0
        while 1:
            if ((xcord + ycord) % 2 == 0) : pygame.draw.rect(window,whiteColor,(xcord*blockSizeX+ cords[0],ycord*blockSizeY+cords[1],blockSizeX,blockSizeY))
            else :  pygame.draw.rect(window,blackColor,(xcord*blockSizeX+ cords[0],ycord*blockSizeY+cords[1],blockSizeX,blockSizeY))
            if (board[ycord][xcord]) :  pygame.draw.rect(window,(0,0,0),(xcord*blockSizeX+ cords[0],ycord*blockSizeY+cords[1],blockSizeX,blockSizeY))
            ycord = ycord + 1
            if ycord >= 8:
                break
        xcord = xcord + 1
        if xcord >= 8:
            break



while is_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = 0
    window.fill(backColor)
    makeBoard((boardPoseX,boardPoseY,boardPoseX+boradsize,boardPoseY+boradsize))
    # loadBorad((boardPoseX,boardPoseY,boardPoseX+boradsize,boardPoseY+boradsize))
    sizeX = sizeX +1

    pygame.display.flip()
    clock.tick(fps)
    # is_running = 0
