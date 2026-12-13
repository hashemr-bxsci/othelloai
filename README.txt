CORNER COMPASS - SIMPLE OTHELLO
===============================

A clean Python/Pygame Othello game. You play Black, the AI plays White.
Black moves first.

WHAT YOU NEED
-------------
- Python 3.9 or newer (python.org)
- Pygame

INSTALL AND RUN IN VS CODE
--------------------------
1. Unzip Corner_Compass_Simple.zip.
2. In VS Code choose File > Open Folder... and open the
   Corner_Compass_Simple folder (the one that contains main.py).
3. Open the terminal: Terminal > New Terminal.
4. Install Pygame:

       python -m pip install pygame

   (On Mac/Linux use:  python3 -m pip install pygame)

5. Run the game:

       python main.py

   (On Mac/Linux use:  python3 main.py)

   You can also open main.py and press the Run (triangle) button
   at the top right of VS Code.

If "python" is not recognized on Windows, try "py" instead:

       py -m pip install pygame
       py main.py

HOW TO PLAY
-----------
- Outlined circles show your legal moves. Click one to place a black disc.
- Trapped white discs flip to black. Then the AI plays White.
- If a player has no legal move, the turn is passed automatically.
- The game ends when neither player can move. The result is shown in the
  window title bar.

CONTROLS
--------
Mouse click  Place a disc on a legal move
R            Restart
ESC          Quit

FILES
-----
main.py   Pygame window, drawing, mouse/keyboard input, asyncio loop.
model.py  Othello rules and board state (legal moves, flips, score).
agent.py  Minimax AI.

AI DETAILS
----------
The AI uses minimax with alpha-beta pruning at search depth 3.
The evaluation adds up:
- a positional weight matrix (corners are good, squares next to them bad)
- mobility (AI legal moves minus your legal moves, times 5)
- piece difference
Moves are simulated with copy.deepcopy.

The AI search runs in the background (asyncio.to_thread), so the window
stays responsive while it thinks. To change the search depth, edit
DEPTH near the top of main.py.
