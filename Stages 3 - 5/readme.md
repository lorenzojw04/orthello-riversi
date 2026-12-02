readme.md


Reversi/Orthello game made in Flask!

This project implements the board game Reversi/Orthello using python, flask, HTML, CSS and Javascript to host and display a web-server based simple board game. 

-----------------------------------------------------------------------------

These are the Flow Diagrams for each Algorithm in each file:

-----------------------------------------------------------------------------

These are the flow diagrams for the algorithms that are used in the components.py file:

-----------------------------------------------------------------------------

Initialise Board:

Is size even?
|-- No --> Error
|-- Yes --> Create empty board --> Place the 4 starting pieces



Print Board:

Print column headers --> Print each row with indexes



Legal Move:

Is the square empty?
|-- No --> Illegal move
|-- Yes --> Scan all directions around
     |-- Opponent pieces followed by own piece(s) --> Legal move
     |-- Else --> Illegal move
  

-----------------------------------------------------------------------------


These are the flow diagrams for the algorithms that are used in the flask_game_engine.py file:

-----------------------------------------------------------------------------

Index Route:

Start --> Render board



Move Route:

Player move --> is it legal?
|-- No --> Fail
|-- Yes --> Place piece --> Place piece --> Flip pieces --> Switch back
AI move -- > Find first legal move that can be played --> Place piece --> Flip pieces --> Switch back
Check win --> If no moves --> Count pieces --> Declare winner
Else --> Continue to next player


Save Game:

Save request --> Write board save state to JSON



Load Game:

Load request --> Read JSON --> restore board layout


Reset Game:

Reset request --> Default board layout --> Default counter layout --> Dark plays first


-----------------------------------------------------------------------------

These are the explanations of how the code functions and what each module does and also the reasoning behind each choice:

-----------------------------------------------------------------------------

For components.py:

-----------------------------------------------------------------------------

initialise_board():

This function initialises the game board with the intended starting pieces. It ensures the board is playable by making sure the size argument is divisible by 2. It then uses the lists to create the starting positions on the board and returns the board.

The reason why the module works like this is so that it returns the board layout in the simplest way possible ensuring it is always playable. Then the rest of the game can be carried out.


print_board():

This function prints the board to the CLI as ASCII also displaying the row and column numbers to help ease of playing the game.

The reason why this function prints out row and column indices is so that during playing the game, it is very easy to see where you can play. If the numbers were not there, the user would need to count how far away from the top left the position of the counter they want to play is instead of just looking at the numbers.



legal_move():

This function determines if a proposed move is legal or not. It runs a check in every direction of the current position of the current player and determines if the move that the player is trying to play is legal or not. It checks that there is at least one opponent piece in-front of our own piece to perform an outflank. If it can be outflanked, it returns True and returns False otherwise.

The reason why this function includes code that searches all around it is so that it ensures that every possible position has been checked and that the player can actually play. This ensures that there are not any bugs in the code from this function. Also, it returns a simple True or False boolean data structure result meaning that the flask_game_engine.py program will have no issue trying to interpret the output.


-----------------------------------------------------------------------------

For flask_game_engine.py:

-----------------------------------------------------------------------------

index():

This function renders the main game board page and returns it to the program.

The reason why this function is because it is just effectively printing out the board and UI elements to the web browser and doesn't need to do too much. This is great as it keeps the code cheap to run and can be run on a wide range of devices.


move():

This function handles a move request from the GUI to the backend in flask. It gets the coordinates from the user's input on the GUI and then runs the bulk of the game logic. It re uses a lot of code used in the components.py file and calls to the legal_move function. It checks if the move is legal or not and then places the piece. It then figures out which colour the opponent is and uses some of the checking logic from legal_move to see if the player can move. It then modifies the mover counter by -1 and switches to the next player's move.

The reason why this function reuses lots of code from other modules is so that there is a consistency throughout the project. This is so that anyone trying to interpret the code will be able to see exactly where the logic has come from. Also, lots of the other functions are contained inside of this one due to it being the main body of the running program. It keeps the code simple so that the web browser doesn't have to call too many functions from various different places. This keeps the code easy to read as well.


ai_next_move():

This function contains the logic for the AI's gameplay system. It does a very simple thing, it scans for first possible place that Light can go to and then plays it. This ensures that the User always has the slight advantage as they can predict where the AI will play next due to its simple algorithm.

The reason why this function is as simple as it is is again because it is very cheap on hardware resources. It is also predictable so that the User always has a slight advantage. It is very interpretable and therefore many people will be able to see how the AI is working.


player_can_move():

This function checks if a player of the colour that is currently playing has any legal moves and can play. It uses lots of previous code from components.py to check its surroundings and act accordingly. It also contains the win/loss/game over check logic and checks after every play if the game has ended yet.

The reason why this function reuses lots of code again from components.py is similar to the reasons stated above. It ensures consistency throughout the project. Also if there are any bugs here, this means that there could also be bugs in the other parts of the project therefore being very easy to change and fix the bugs as the code is very similar.


save_game():

This function saves the current game state to a JSON file that can be loaded by the program. It saves the file in the same directory as the flask_game_engine.py and components.py files so it is easy to access.

The reason why this function saves the JSON to the same folder as the other project files is so that the User can easily move the file around if they want to save the game that they are currently playing.


load_game():

This function loads a previously saved game state from a prior instance of the game from the JSON file. It requires the file to be placed in the same directory as the flask_game_engine.py and components.py files.

The reason why this function loads the game from the same location as the project file is similar to the reasoning for save_game() - so that it is easy to access for the User.


reset_game():

This function is a simple game reset function that sets all values to their default values so that the game can be played again on request from the user.

The reason why this function is implemented is so that the User can reset the program whenever they want if they are not happy with how the game is going or if they simply want to reset the game at any point.

-----------------------------------------------------------------------------

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.

