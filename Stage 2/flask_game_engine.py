from flask import Flask, render_template, request, jsonify
import json
import os
from components import initialise_board, legal_move

#initialise flask
orthello_app = Flask(__name__)
orthello_app.secret_key = "thisisasecret"

#we can re use lots and lots of code from the CLI game_engine to make life easier for us
#let's set up the game here as before
board = initialise_board()
move_counter = 60
current_player = "Dark "
save_file = "orthelloreversi_saved_game.json"


#this is required by the HTML file so the board renders using JS
@orthello_app.route("/")
def index():
    return render_template("Othello Board.html", game_board=board)


#this will now handle a move request from the GUI
@orthello_app.route("/move")
def move():
    global board, current_player, move_counter

    #get coordinates from JavaScript
    x = int(request.args.get("x")) - 1
    y = int(request.args.get("y")) - 1
    coordinates = (y, x)

    #check if the move is legal or not
    if not legal_move(current_player, coordinates, board):
        return jsonify({
            "status": "fail",
            "message": "This is an illegal move, try again."
        })

    #place the piece
    board[y][x] = current_player

    #lots of this code is reused here from game_engine.py
    #figure out which colour the opponent is
    if current_player == "Light":
        colour_of_opponent = "Dark "
    else:
        colour_of_opponent = "Light"

    #we can reuse some of the checking logic code from legal_move in the components file
    directions_to_check = [(-1, 0), (1, 0), (0, -1), (0, 1),
                           (-1, 1), (-1, -1), (1, -1), (1, 1)]

    size_of_board = len(board)

    #this part is scanning each direction 
    for change_in_row, change_in_column in directions_to_check:
        row_anticipated = y + change_in_row
        column_anticipated = x + change_in_column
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
                for r, c in captured_squares:
                    board[r][c] = current_player
                break
            
            #if the square is empty we stop the scan and break
            else:
                break

    move_counter -= 1

    #let's now see if the player can move or not
    def player_can_move(colour):
        return any(
            legal_move(colour, (row, column), board)
            for row in range(len(board))
            for column in range(len(board))
        )

    can_dark_move = player_can_move("Dark ")
    can_light_move = player_can_move("Light")

    #check for win
    if can_dark_move == False and can_light_move == False:

        dark_total = 0
        light_total = 0
        for row in board:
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
            "board": board
        })

    #swap the player who is currently playing
    if current_player == "Light":
        next_player = "Dark "
    else:
        next_player = "Light"

    if player_can_move(next_player):
        current_player = next_player

    return jsonify({
        "status": "success",
        "board": board,
        "player": current_player.strip()
    })


#now let's save the game into a json file
@orthello_app.route("/save_game")
def save_game():
    global board, current_player, move_counter, save_file

    data_to_save = {
        "board": board,
        "current_player": current_player,
        "move_counter": move_counter
    }

    with open(save_file, "w") as f:
        json.dump(data_to_save, f)

    return jsonify({"status": "saved"})


#now let's load the game from the json file
@orthello_app.route("/load_game")
def load_game():
    global board, current_player, move_counter, save_file

    if os.path.exists(save_file):
        with open(save_file, "r") as f:
            loaded_data = json.load(f)

        board = loaded_data["board"]
        current_player = loaded_data["current_player"]
        move_counter = loaded_data["move_counter"]

    return jsonify({
        "status": "loaded",
        "board": board,
        "player": current_player.strip()
    })


#reset the game
@orthello_app.route("/reset_game")
def reset_game():
    global board, move_counter, current_player

    board = initialise_board()
    move_counter = 60
    current_player = "Dark "

    return jsonify({
        "status": "reset",
        "board": board,
        "player": current_player.strip()
    })


#ensure the game runs when the file is ran
if __name__ == "__main__":
    orthello_app.run(debug = True)
