"""
These are the game components for the Reversi/Orthello game.
It includes the modules for initialising the board, printing the board and determining whether a move is legal or not
"""

def initialise_board(size: int = 8):

    """
    This function will initialise a Reversi/Orthello board with the starting pieces
    """

    #make sure the board is playable:
    if size % 2 != 0:
        raise ValueError("You need to make sure your board size is even in order to play!")
    
    #let's set up the board so that it has 2 lists, one for x and one for y
    board = [["None " for i in range(size)] for i in range(size)]

    #find the middle to start the initial layout
    middle_of_board = int(size / 2)

    #place the 4 counters in the correct pattern on the board
    board[middle_of_board - 1][middle_of_board - 1] = "Light"
    board[middle_of_board - 1][middle_of_board] = "Dark "
    board[middle_of_board][middle_of_board - 1] = "Dark "
    board[middle_of_board][middle_of_board] = "Light"

    return board


def print_board(board):
    
    """
    This function will print the board with row and column indices 
    """

    size_of_board = len(board)

    #print the column numbers at the top of the screen so we can actually see where each value is
    print("     " + " ".join(f"{col: 5}" for col in range(size_of_board)))

    #now also print the rows and their numbers so we can see the board
    for row_index, row in enumerate(board):
        print(f"{row_index:2}  " + " ".join(cell for cell in row))


def legal_move(colour: str, coordinate: tuple, board):
    
    """
    Thi function will determine if a proposed move is legal in the Reversi/Orthello game
    """

    size_of_board = len(board)
    
    #set up board
    row, column = coordinate
    
    #gotta make sure the square is empty in order to play
    if board[row][column] != "None ":
        return False
    
    #figure out what colour the opponent's is
    if colour == "Light":
        colour_of_opponent = "Dark "
    else:
        colour_of_opponent = "Light"

    #map of the directions to check relative to the position of the square we are on/trying to go to
    directions_to_check = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, 1), (-1, -1), (1, -1), (1, 1)]
    #                       vertical directions, horizontal and diagonal here.....

    for change_in_row, change_in_column in directions_to_check:

        #set up where the player wants to go
        row_anticipated = row + change_in_row
        column_anticipated = column + change_in_column
        opponent_is_here = False

        #the logic for allowing or disallowing the move
        while 0 <= row_anticipated < size_of_board and 0 <= column_anticipated < size_of_board:
            current_square = board[row_anticipated][column_anticipated]

            #if player is there
            if current_square == colour_of_opponent:
                row_anticipated += change_in_row
                column_anticipated += change_in_column
                opponent_is_here = True

            #at least one opponent piece infront of our own for an outflank
            elif current_square == colour:
                if opponent_is_here:
                    return True
                else:
                    break

            #if the square is empty           
            else:
                break
    
    #if all else fails then the play is illegal therefore return false here
    return False
