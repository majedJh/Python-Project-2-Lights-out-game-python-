__author__ = "9078084, Aljajeh"
# Made with no AI <3

import copy
import random

# start functions


def createBoard(size=5):
    """Creates an initial (all lights off) board with a given size and returns it"""
    size = int(size)
    board = []
    for i in range(size):
        board.append([])
        for j in range(size):
            board[i].append(0)

    return board


def toggleSquare(board=[], position=()):
    """Toggles a single square in a given positon on the board and returns a copy of the adjusted board"""
    i, j = position
    board = copy.deepcopy(board)
    if board[i][j] == 0:
        board[i][j] = 1
    else:
        board[i][j] = 0
    return board


def toggle(board=[], postion=()):
    """Toggles a square on the board with the squares around it according to the game rules, returns
    the adjusted board"""
    i, j = postion
    print("toggled square for testing purposes")
    print("toggled", i, j)
    board = copy.deepcopy(board)
    board = toggleSquare(board, (i, j))
    if validatePostion(board, (i - 1, j)):
        board = toggleSquare(board, (i - 1, j))
    if validatePostion(board, (i + 1, j)):
        board = toggleSquare(board, (i + 1, j))
    if validatePostion(board, (i, j - 1)):
        board = toggleSquare(board, (i, j - 1))
    if validatePostion(board, (i, j + 1)):
        board = toggleSquare(board, (i, j + 1))

    # print(board)
    return board


def validatePostion(board, postion):
    """ "Validates that a poisition belongs to the given board, returns a boolean accordingly"""
    i, j = postion
    if (
        type(i) is int
        and type(j) is int
        and 0 <= i < len(board)
        and 0 <= j < len(board[len(board) - 1])
    ):
        return True
    else:
        return False


def drawBoard(board):
    """ "Draws (prints) a given board"""
    print("\n")
    print(" ", end=" ")
    for i in range(len(board[len(board) - 1])):
        print(i, end=" ")

    print("\n")

    rowCounter = 0  # just for printing reasons
    for i in board:
        print(rowCounter, end=" ")
        for j in i:
            if j == 0:
                print(".", end=" ")
            else:
                print("#", end=" ")
            # print(j, end=" ")
        rowCounter += 1
        print("\n")


def checkIfSolved(board):
    """Checks if a given board is fully solved, returns a boolean accordingly"""
    for i in board:
        for j in i:
            if j == 1:
                return False
    return True


def generateStartingBoard(size=5, moves=5):
    """ "Generates a starting n x n board by creating a turned-off one then toggling n-moves random squares,
    returns the ready-to-play board"""
    board = createBoard(size)  # initializing the board
    toggledSquaresSet = set()
    for i in range(moves):
        iInBoard = random.randint(0, size - 1)
        jInBoard = random.randint(0, size - 1)
        while (iInBoard, jInBoard) in toggledSquaresSet:
            iInBoard = random.randint(0, size - 1)
            jInBoard = random.randint(0, size - 1)
        board = toggle(board, (iInBoard, jInBoard))
        toggledSquaresSet.add((iInBoard, jInBoard))

    while checkIfSolved(board):
        board = generateStartingBoard(size, moves)
    return board


# end functions
# start testing

if __name__ == "__main__":
    myBoard = generateStartingBoard(5, 5)
    drawBoard(myBoard)
