from components import initialise_board, print_board, legal_move

def cli_coords_input():
    
    while True:
        try:
            #takes the coordinates as a string and then splits it into two 
            coordinates = str(input("Enter the coordinates of your next counter"))
            coordinates_split = coordinates.split(",")

            #checks to see if the coordinates were entered properly
            if len(coordinates.split(",")) != 2:
                raise ValueError("Need to make sure you enter the coordinates in the correct format (row,column)")

            #takes each part of the string and converts it to the numerical system
            row = int(coordinates_split[0])
            column = int(coordinates_split[1])

            #if a negative value is entered, flip it to positive 
            if row < 0 or column < 0:
                row = row * -1
                column = column * -1
                print("Negative coordinate detected, automatically flipped to positive assuming error (check you entered it correctly)")

            return(row, column)
        
        #if something goes wrong, print error
        except:
            print(f"Error occurred: {ValueError}. Try the input again.")

def simple_game_loop():

    print("Hello and Welcome to Orthello/Reversi! Let's play!")

    #let's start up the board here, 60 moves allowed and dark starts
    board = initialise_board()
    print_board(board)
    move_counter = 60
    current_player = "Dark "

    #the game loop starts here
    while move_counter > 0:

        #returns True if the current player has a free space to play in
        can_move = any(legal_move(current_player, (row, column), board)
            #check if there are any possibilities of the current player being able to play
            for row in range(len(board))
            for column in range(len(board))
        )
        
        #now the code for flipping the outflanked players if the move is valid
        if can_move == True:
            print(f"{current_player.strip()}'s turn")
            coordinates = cli_coords_input()

            if legal_move(current_player, coordinates, board):
                row, column = coordinates
                board[row][column] = current_player 

                #figure out which colour the opponent is
                if current_player == "Light":
                    colour_of_opponent = "Dark "
                else:
                    colour_of_opponent = "Light"

                #we can reuse some of the checking logic code from legal_move in the components file
                directions_to_check = [(-1, 0), (1, 0), (0, -1), (0, 1),
                                       (-1, 1), (-1, -1), (1, -1), (1, 1)]

                size_of_board = len(board)

                #this part is scanning each deirection 
                for change_in_row, change_in_column in directions_to_check:
                    row_anticipated = row + change_in_row
                    column_anticipated = column + change_in_column
                    captured_squares = []

                    #this part is scanning across the board until the edge is hit
                    while 0 <= row_anticipated < size_of_board and 0 <= column_anticipated < size_of_board:
                        current_square = board[row_anticipated][column_anticipated]

                        #the square being captured here
                        if current_square == colour_of_opponent:
                            captured_squares.append((row_anticipated, column_anticipated))
                            row_anticipated += change_in_row
                            column_anticipated += change_in_column

                        #the flip is happening here
                        elif current_square == current_player:
                            for row, column in captured_squares:
                                board[row][column] = current_player
                            break
                        
                        #if the square is empty we stop the scan and break
                        else:
                            break

                move_counter -= 1
                
            else:
                print("That move is not legal, try a different move")
                continue

        else:   
            print(f"No legal moves were found for {current_player.strip()}. The play will be handed over to the next player")
            # immediately swap and skip to the next player here so that the program doesn't get stuck
            if current_player == "Light":
                current_player = "Dark "
            else:
                current_player = "Light"
            print_board(board)
            continue

        print_board(board)

        #swap the player who is currently playing
        if current_player == "Light":
            current_player = "Dark "
        else:
            current_player = "Light"

        #now lets check if there are any legal moves left
        #for dark
        can_dark_move = any(legal_move("Dark ", (row, column), board)
            for row in range(len(board))
            for column in range(len(board))
        )

        #for light
        can_light_move = any(legal_move("Light", (row, column), board)
            for row in range(len(board))
            for column in range(len(board))
        )

        #see if either dark or light can move
        if can_dark_move == True or can_light_move == True: 
            pass 
        else: 
            break

    #game over part
    print("Game over now, lets see who won!")

    #tally up total number of cells with a white or black on it
    dark_total = 0
    light_total = 0
    for row in board:
        for cell in row:
            if cell == "Dark ":
                dark_total += 1
            elif cell == "Light":
                light_total += 1

    #display who won and the totals
    if dark_total > light_total:
        print(f"Dark won with {dark_total} cells, winning by {dark_total - light_total} cells! Light had {light_total} cells. ")
    elif dark_total < light_total:
        print(f"Light won with {light_total} cells, winning by {light_total - dark_total} cells! Dark had {dark_total} cells. ")
    else:
        print(f"It's a draw as both Dark and Light had {dark_total} cells!")


if __name__ == "__main__":
    simple_game_loop()
