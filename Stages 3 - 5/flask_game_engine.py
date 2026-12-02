"""This is a Flask based game engine for the Reversi/Orthello game.
This uses much of the logic from game_engine.py but also has a GUI and contains a simple AI opponent
"""


import json
import os
from flask import Flask, render_template, request, jsonify
from components import initialise_board, legal_move


#initialise flask
orthello_app = Flask(__name__)
orthello_app.secret_key = "thisisasecret"

#we can re use lots and lots of code from the CLI game_engine to make life easier for us
#let's set up the game here as before
BOARD = initialise_board()
MOVE_COUNTER = 60
CURRENT_PLAYER = "Dark "
SAVE_FILE = "orthelloreversi_saved_game.json"


#this is required by the HTML file so the board renders using JS
@orthello_app.route("/")
def index():

    """
    This function renders the main Reversi/Orthello board page
    """
    return render_template("Othello Board.html", game_board = BOARD)


#this will now handle a move request from the GUI
@orthello_app.route("/move")
def move():

    """
    This function handles a move request from the GUI to the backend in flask here
    """
    global BOARD, CURRENT_PLAYER, MOVE_COUNTER

    #get coordinates from JavaScript
    x = int(request.args.get("x")) - 1
    y = int(request.args.get("y")) - 1
    coordinates = (y, x)

    #check if the move is legal or not
    if not legal_move(CURRENT_PLAYER, coordinates, BOARD):
        return jsonify({
            "status": "fail",
            "message": "This is an illegal move, try again."
        })

    #place the piece
    BOARD[y][x] = CURRENT_PLAYER

    #lots of this code is reused here from game_engine.py
    #figure out which colour the opponent is
    if CURRENT_PLAYER == "Light":
        colour_of_opponent = "Dark "
    else:
        colour_of_opponent = "Light"

    #we can reuse some of the checking logic code from legal_move in the components file
    directions_to_check = [(-1, 0), (1, 0), (0, -1), (0, 1),
                           (-1, 1), (-1, -1), (1, -1), (1, 1)]

    size_of_board = len(BOARD)

    #this part is scanning each direction 
    for change_in_row, change_in_column in directions_to_check:
        row_anticipated = y + change_in_row
        column_anticipated = x + change_in_column
        captured_squares = []

        #this part is scanning across the board until the edge is hit
        while 0 <= row_anticipated < size_of_board and 0 <= column_anticipated < size_of_board:
            current_square = BOARD[row_anticipated][column_anticipated]

            #the square being captured here
            if current_square == colour_of_opponent:
                captured_squares.append((row_anticipated, column_anticipated))
                row_anticipated += change_in_row
                column_anticipated += change_in_column

            #the flip is happening here
            elif current_square == CURRENT_PLAYER:
                for r, c in captured_squares:
                    BOARD[r][c] = CURRENT_PLAYER
                break
            
            #if the square is empty we stop the scan and break
            else:
                break

    MOVE_COUNTER -= 1

    #after the human moves, switch to Light (AI)
    CURRENT_PLAYER = "Light"

    #now let's implement a very simple way of an AI playing. It will play as light and choose the first legal move that it finds
    def ai_next_move():

        """
        This function will find the next move for the Light AI player
        """

        for row in range(len(BOARD)):
            for column in range(len(BOARD)):
                if legal_move("Light", (row, column), BOARD):
                    return (row, column)
        return None

    #let's now see if the player can move or not
    def player_can_move(colour):

        """
        This function checks if a player of the colour that is currently playing has any legal moves
        """

        return any(
            legal_move(colour, (row, column), BOARD)
            for row in range(len(BOARD))
            for column in range(len(BOARD))
        )

    can_dark_move = player_can_move("Dark ")
    can_light_move = player_can_move("Light")

    #Here is where AI will play as light
    if CURRENT_PLAYER == "Light":

        #if Light cannot move skip its turn
        if not can_light_move:
            CURRENT_PLAYER = "Dark "
        else:
            ai_move = ai_next_move()

            #AI should always find a move here because can_light_move was True
            row, column = ai_move
            BOARD[row][column] = "Light"

            colour_of_opponent = "Dark "

            directions_to_check = [(-1, 0), (1, 0), (0, -1), (0, 1),
                                   (-1, 1), (-1, -1), (1, -1), (1, 1)]

            size_of_board = len(BOARD)

            #this part is scanning each direction 
            for change_in_row, change_in_column in directions_to_check:
                row_anticipated = row + change_in_row
                column_anticipated = column + change_in_column
                captured_squares = []

                while 0 <= row_anticipated < size_of_board and 0 <= column_anticipated < size_of_board:
                    current_square = BOARD[row_anticipated][column_anticipated]

                    if current_square == colour_of_opponent:
                        captured_squares.append((row_anticipated, column_anticipated))
                        row_anticipated += change_in_row
                        column_anticipated += change_in_column

                    elif current_square == "Light":
                        for r, c in captured_squares:
                            BOARD[r][c] = "Light"
                        break

                    else:
                        break

            MOVE_COUNTER -= 1
            CURRENT_PLAYER = "Dark "

    #FINAL turn check AFTER AI:
    #if Dark cannot move, the turn goes BACK to Light
    if not player_can_move("Dark "):
        CURRENT_PLAYER = "Light"

    
    can_dark_move = player_can_move("Dark ")
    can_light_move = player_can_move("Light")

    #check for win
    if not can_dark_move and not can_light_move:

        dark_total = 0
        light_total = 0
        for row in BOARD:
            for cell in row:
                if cell == "Dark ":
                    dark_total += 1
                elif cell == "Light":
                    light_total += 1

        if dark_total > light_total:
            winner = f"Dark won with {dark_total} cells, winning by {dark_total - light_total} cells! Light had {light_total} cells."
        elif light_total > dark_total:
            winner = f"Light won with {light_total} cells, winning by {light_total - dark_total} cells! Dark had {dark_total} cells."
        else:
            winner = f"It's a draw as both Dark and Light had {dark_total} cells!"

        return jsonify({
            "finished": winner,
            "board": BOARD
        })
   

    return jsonify({
        "status": "success",
        "board": BOARD,
        "player": CURRENT_PLAYER.strip()
    })


#now let's save the game into a json file
@orthello_app.route("/save_game")
def save_game():

    """
    This function will save the current game state to a JSON file that can be copied and used elsewhere
    """

    global BOARD, CURRENT_PLAYER, MOVE_COUNTER, SAVE_FILE

    data_to_save = {
        "board": BOARD,
        "CURRENT_PLAYER": CURRENT_PLAYER,
        "MOVE_COUNTER": MOVE_COUNTER
    }

    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data_to_save, f)

    return jsonify({"status": "saved"})


#now let's load the game from the json file
@orthello_app.route("/load_game")
def load_game():

    """
    This function will load a previously saved game state from a prior created JSON file
    """

    global BOARD, CURRENT_PLAYER, MOVE_COUNTER, SAVE_FILE

    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            loaded_data = json.load(f)

        BOARD = loaded_data["board"]
        CURRENT_PLAYER = loaded_data["CURRENT_PLAYER"]
        MOVE_COUNTER = loaded_data["MOVE_COUNTER"]

    return jsonify({
        "status": "loaded",
        "board": BOARD,
        "player": CURRENT_PLAYER.strip()
    })


#reset the game
@orthello_app.route("/reset_game")
def reset_game():

    """
    This function simply resets the game to its beginning state if the user wants to reset the game at any point
    """
    global BOARD, MOVE_COUNTER, CURRENT_PLAYER

    BOARD = initialise_board()
    MOVE_COUNTER = 60
    CURRENT_PLAYER = "Dark "

    return jsonify({
        "status": "reset",
        "board": BOARD,
        "player": CURRENT_PLAYER.strip()
    })


#ensure the game runs when the file is ran
if __name__ == "__main__":
    orthello_app.run(debug = True)
