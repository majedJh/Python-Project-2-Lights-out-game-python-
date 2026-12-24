__author__ = "9078084, Aljajeh"
# Made with no AI <3

from epr_04_lights_out_logic import generateStartingBoard, drawBoard, validatePostion, toggle, checkIfSolved

# start function
def printInvalid(): # did a function for it because i think I'll use it multiple times 
    """"Tells the user that his input is invalid and asks him to input again"""
    print("invalid input, please try again")

def isValidFormat(inputListFromString):
    """"Validates the user's position's input format, returns true if valid and false if not"""
    if inputListFromString[0].strip().lower() == "q" and len(inputListFromString) == 1:
        return True
    if len(inputListFromString) == 2 and inputListFromString[0].isdigit() and inputListFromString[1].isdigit():
        return True
    else:
        return False

def inputFormattedPosition(): # splitted the logic into three functions to avoid any repeated 
                              # block of code / hardcoding

    """Asks user for position input or to end the runnig game. Returns the position if the user enters
     a valid position, reasks for the input if the user inputs in an unvalid format and returns false
     if the user enters q (end running game)"""
    
    inputString = input("enter the x and y in the form 'x y' e.g. 1 3, or q to exit ")
    inputListFromString = inputString.split()


    while not isValidFormat(inputListFromString):
        printInvalid()
        inputString = input("enter the x and y in the form 'x y' e.g. 1 3, or q to exit ")
        inputListFromString = inputString.split()

    if inputListFromString[0].strip().lower() == "q" and len(inputListFromString) == 1:
        print("entered q") # for testing
        return False
    x = int(inputListFromString[0])
    y = int(inputListFromString[1])
    return (x, y)


def inputPosition(board):
    """"Checks the validity of the user's position input relative to board, returns the position
     if valid and false if the user enters q (end running game)"""
    userInput = inputFormattedPosition()
    position = (0,0) # initializing

    if not userInput:
        return userInput
    else:
        position = userInput
    while not validatePostion(board, position):
        print("the square is outside the board, please try again!")
        position = inputFormattedPosition()

    return position

def printCurrentMovesCount(movesDone, movesLeft):
    """"Prints the user's current moves count"""
    print("you did", movesDone, "move(s), you still have", movesLeft)

def endGameByExit(movesDone, movesLeft):
    """Prints end game when the user enters q and shows the moves count"""
    print("game ended")
    printCurrentMovesCount(movesDone, movesLeft)

def endGameByWinning(movesDone):
    """"Prints end game when the user wins and shows the move count"""
    print("congrats you won!, you used", movesDone, "move(s)")

def endGameByNoMoreMoves(movesDone):
    """"Prints end game when the user runs out of moves and shows the move count"""
    print("agh, you ran out of moves, you used", movesDone, "move(s)")

def isValidReplay(replayInput):
    """Validates the format of the user's replay inquery input. Returns true if valid
     and false if not"""
    if replayInput.strip().lower() == "y" or replayInput.strip().lower() == "n":
        return True
    else:
        return False

def inputReplay():
    """Asks the user for replay, handles the input, then returns true if yes and false if not"""
    replayInput = input("do you want to play again? y/n ")

    while not isValidReplay(replayInput):
        printInvalid()
        replayInput = input("do you want to play again? y/n ")

    if replayInput.strip().lower() == "y":
        return True
    else:
        return False

def playLightsOut():
    """Handles / runs the game's track"""

    isProgramEnded = False

    while not isProgramEnded:
        isGameFinished = False
        boardSize = totalMoves = 5
        movesDone = 0

        print("welcome to lights out!")
        board = generateStartingBoard(boardSize, totalMoves)
        while not isGameFinished:
            drawBoard(board)
            movesLeft = totalMoves - movesDone
            if movesDone != 0:
                printCurrentMovesCount(movesDone, movesLeft)
            userInput = inputPosition(board)
            if not userInput:
                endGameByExit(movesDone, movesLeft)
                isGameFinished = True
                break
            else:
                position = userInput

            board = toggle(board, position)
            movesDone += 1
            if checkIfSolved(board):
                endGameByWinning(movesDone)
                drawBoard(board)
                isGameFinished = True
                break
            if movesDone == totalMoves:
                endGameByNoMoreMoves(movesDone)
                drawBoard(board)
                isGameFinished = True

        isProgramEnded = not inputReplay()
    
# end functions
# start main + testing

if __name__ == "__main__":
    playLightsOut()
    # board = generateStartingBoard(5, 5)
    # position = inputPosition(board)