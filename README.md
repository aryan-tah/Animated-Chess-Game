[![Python Testing](https://github.com/cs100/final-project-cs100_sec_23_group12/actions/workflows/python-package.yml/badge.svg)](https://github.com/cs100/final-project-cs100_sec_23_group12/actions/workflows/python-package.yml)

# Animated Chess Game
### Authors:
- [Aryan Tah](https://github.com/AryanTah2005)
- [Tanishq Mano](https://github.com/tanishqmano)
- [Daniyal Bhat](https://github.com/daniyalbhat34)
- [Faizan Ahmad](https://github.com/fahma020)


## Project Overview

This project aims to enhance the chess experience by making it both more engaging and competitive. By adding dynamic animations, we aim to deepen user involvement and create a visually stimulating experience. Our goal is to blend traditional chess with modern, interactive features, ensuring the game is both enjoyable and immersive.

### Technology Stack

The project will be developed using Python, using the animation libraries like Pygame, python-chess and Logic controller.

### Key Features

- **Standard Chess Gameplay**: The game will strictly follow the traditional rules of chess, ensuring a familiar and fair experience for players. It will be support local 1v1's and a match against an AI Bot. 
- **Animated Chessboard**: Players will witness with animation that depict each move and interaction.


### User Interaction

- **Input**: User input will be captured via mouse clicks to move chess pieces.
- **Output**: The game will respond with real-time updates to the chessboard, showcasing piece movements and animated captures.

## Navigation Diagram
![Navigation diagram](images/navigation_diagram.png)

### Descriptions :

##### Starting Point
- This is where the user begins their journey in the app. From here, they are taken to the Main Menu.

##### Main Menu
The central hub of the app. Users can choose from three options:
- Play – Start a new game.
- History – View past game records.
- Exit – Close the app.

##### Play Option
- When the user selects Play, they are taken to the Levels Screen, where they can pick a level to play.
- After selecting a level, they move to the Game Screen, where the actual gameplay happens.

##### History Option
- Choosing History takes the user to the Game History Screen, which shows past game results or progress.

##### Exit Option
- Selecting Exit closes the app, taking the user back to the start.

##### Level Screen
- After Play button is selected, it takes you to the level screen, where it will let you choose the level of the engine the user will be playing against.

##### Game over
- When the user wins or loses, the game screen is changed to the game over screen, where we can see if the player won or not.
- After game over, it takes you to main menu.

##### History Screen
- When the user selects the History option in the menu, it takes you the history screen where you could see the history of the player's game and it could also takes you to main menu.
- It also shows the engine's level the player plays against. 

## Screen Layouts


#### Main Menu
![Screen layout](images/main_menu.png)

- **Main Menuu** is the first screen where the user will interact and will be directed to their desired options that they select.

#### Levels Screen
![Screen layout](images/LevelsScreen.png)

- **Levels Screen** can be seen by the user when the user select the play option in the main menu and it will give the player the option to select different difficulties that he could play.

#### Game Screen
![Screen layout](images/game_screen.png)

- **Game Screen** is the screen where you can see after the levels screen and where you could play the game.

#### History
![Screen layout](images/HistoryPage.png)

- **History Screen** is seen when the user select the Match History option in the main menu

#### GameOver
![Screen layout](images/GameOver.png)

- **Game Over Screen** is the screen the user sees when the game ends.
- It shows if the player won or lost against the computer.


## Class Diagram
![Class Diagram](images/UML_Diagram_Template.png)

### Relationships in the Chess Game:

#### Composition (◆)
- **ChessGame** owns **Board**, **Player** and **AIPlayer**.
- **Board** owns multiple **Piece** objects.
- If the **Board** is deleted, all **Pieces** also disappear.

#### Inheritance (▷)
- **Piece** is an abstract class inherited by **Pawn**, **Rook**, **Queen**, etc.
- Each subclass implements specific movement rules.

#### Association (—)
- **Player** interacts with **Board** to make moves.
- **AIPlayer** fetches the best move from **Stockfish**.
- **Piece** queries **Board** to validate its moves.

## Updated Class Diagram
```mermaid
classDiagram
    direction TB

    %% Config class to store constants
    class Config {
        <<static>>
        +SQUARE_SIZE: int
        +LIGHT_BROWN: tuple
        +DARK_BROWN: tuple
        +ANIMATION_SPEED: int
        +HIGHLIGHT_COLOR: tuple
        +MENU_BACKG_COLOR: tuple
    }

    %% Board.py manages the board UI
    class Board {
        +draw_board(screen, board, selected_square, last_move_square)
    }

    %% Pieces.py handles loading and rendering pieces
    class Pieces {
        -piece_images: dict
        +load_pieces()
        +draw_pieces(screen, board)
    }

    %% Animation.py manages piece movement animations
    class Animation {
        +animate_move(screen, start_square, end_square, piece_key, board)
    }

    %% ChessGame (from chess_game.py) acts as the game controller
    class ChessGame {
        - board: chess.Board
        - ai_player: AIPlayer
        +init_game()
        +handle_move(player_move)
        +check_game_over()
    }

    %% Main.py serves as the primary game loop and aggregates screens
    class Main {
        +run_game_loop()
    }

    %% AIPlayer represents a wrapper around the Stockfish engine
    class AIPlayer {
        - engine: Stockfish
        + get_best_move(board): chess.Move
        + set_elo(elo: int)
    }

    %% UIComponent defines a common interface for UI elements
    class UIComponent {
        <<abstract>>
        +draw(screen)
    }

    %% Button represents a clickable UI element
    class Button {
        +drawButton(screen, x, y, text)
    }

    %% Menu handles the game menu
    class Menu {
        -buttons: List~Button~
        +drawMenu()
    }

    %% Stockfish engine for AI player (standalone)
    class Stockfish {
        + set_position(moves)
        + get_best_move()
        + set_elo(elo: int)
    }

    %% New class: MatchHistoryViewer handles viewing and replaying past matches.
    class MatchHistoryViewer {
        +loadMatchHistory() : list
        +displayHistory(screen)
        +replayMatch(screen, match)
    }

    %% New class: LevelsScreen displays the level selection interface.
    class LevelsScreen {
        +displayLevels(screen)
    }
    
    %% New class: Promotion handles pawn promotion.
    class Promotion {
        +promotion_screen(screen, color_pieces) : chess.Piece
    }

    %% Relationships

    %% Inheritance: UIComponent is the base for all UI elements.
    UIComponent <|-- Button
    UIComponent <|-- Menu
    UIComponent <|-- MatchHistoryViewer
    UIComponent <|-- LevelsScreen
    UIComponent <|-- Promotion

    %% Composition: Main manages core game components.
    Main *-- Board : composes
    Main *-- Pieces : composes
    Main *-- Animation : composes
    Main *-- ChessGame : composes

    %% Aggregation: Main interacts with Menu, MatchHistoryViewer, LevelsScreen and Promotion.
    Main o-- Menu : aggregates
    Main o-- MatchHistoryViewer : aggregates
    Main o-- LevelsScreen : aggregates
    Main o-- Promotion : aggregates

    %% Composition: Menu owns buttons.
    Menu *-- Button : composes

    %% Aggregation: ChessGame aggregates AIPlayer (optional).
    ChessGame o-- AIPlayer : aggregates

    %% Aggregation: AIPlayer interacts with Stockfish (but Stockfish can exist independently).
    AIPlayer o-- Stockfish : aggregates

    %% Configuration dependencies
    ChessGame --> Config : uses
    Board --> Config : uses
    Pieces --> Config : uses
    Animation --> Config : uses
    Menu --> Config : uses
    MatchHistoryViewer --> Config : uses
    LevelsScreen --> Config : uses
    Promotion --> Config : uses
```
## Changes to Our UML Diagram

We made the following improvements to our UML diagram:

- **Added an Animation Class**  
  - This prevents the need to include animation functions in other classes, maintaining the **Single Responsibility Principle**.  
  - It allows for easier animation implementation.

- **Updated the Pieces Class**  
  - The class now contains `draw_pieces` and `load_pieces` functions.  
  - Although this might seem like a **Single Responsibility Principle** violation, it aligns with the class’s purpose of managing piece representation.  
  - This update simplifies animation handling.

- **Introduced a Button Class**  
  - It contains the `draw_button` function, removing the need for separate draw functions in every class using buttons.  
  - Both the `Menu` class and `ChessGame` class use this class, demonstrating **Composition** as they contain buttons.  

- **Eliminated Liskov Substitution Principle Violations**  
  - No overridden functions in inherited classes, ensuring proper adherence to this principle.

- **Fixed Interface Segregation Principle Violations**  
  - Previously, child classes (e.g., Pawn, Bishop) contained unnecessary `move` functions.  
  - Now, movement handling is fully managed by the **Python Chess Library**, removing redundancy and reducing code complexity.

- **Ensured Compliance with the Open/Closed Principle**  
  - The `Draw` class allows us to create buttons without modifying the existing code.  
  - This enabled us to efficiently implement buttons in the main menu by simply adjusting their positions.  

These changes improved code maintainability, reusability, and adherence to SOLID principles.  

## Screenshots

> Below are screenshots showcasing different parts of the application, illustrating the interface and functionality in action.

### 🏠 **Main Menu**
The main menu provides access to different game modes, match history, and settings. Players can start a new game, view match history, or exit.

![Main Menu](images/real_main_menu.png)

---

### 📶 **Levels Screen**
The levels screen allows players to select the AI difficulty level. Higher levels correspond to stronger AI opponents.

![Levels Screen](images/real_levels_screen.png)

---

### 🤖 **AI Player Screen**
In this mode, the player competes against the AI. The Stockfish engine calculates optimal moves based on the selected difficulty.

![AI Player Screen](images/real_ai_player_screen.png)

---

### 👥 **One vs One Screen**
This mode allows two players to compete on the same device. The board flips after every move allowing the other user to play. 

![One vs One Screen](images/real_one_v_one_screen.png)

---

### 📜 **Match History Screen**
The match history screen displays past games with options to replay them move-by-move.

![Match History Screen](images/real_match_history_screen.png)

 ## Installation/Usage
1. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Download stockfish from the link [Download stockfish application](https://stockfishchess.org/download/). And to implement the stockfish, you should assign a path for the application in the variable `CHESS_ENGINE_PATH`.
 
3. Set the `CHESS_ENGINE_PATH` environment variable to the path of your Stockfish engine executable. Add the file path of the stockfish exectutable in your config file.

    ### On Windows (Command Prompt):
        set CHESS_ENGINE_PATH=C:\path\to\stockfish.exe


    ### On Windows (PowerShell):
       $env:CHESS_ENGINE_PATH="C:\path\to\stockfish.exe"

    ### On macOS/Linux:
        export CHESS_ENGINE_PATH=/path/to/stockfish
  

4. Run the game:

       python main.py
  

## Usage

- Follow the on-screen instructions to play the game.
 ## Testing Overview

This project includes automated **unit tests** to ensure correctness, stability, and smooth execution of all key features.


## Testing

### How the Test Cases Work

Each module is tested independently using Python’s built-in `unittest` framework along with **mocking techniques** to simulate game behavior without requiring manual input. We’ve also integrated a custom test runner that outputs detailed status messages for every test case:

- **Passing tests** are displayed as:  
  `TestCaseName - PASSED ✅`
- **Failing or errored tests** are displayed as:  
  `TestCaseName - FAILED ❌`

Below is an overview of the test coverage for key modules:

#### ✅ **Chess Engine (`chess_engine.py`)**
- Verifies that the AI selects optimal moves.
- Tests adjustments to the engine's skill level.
- Ensures proper cleanup and resource management for the Stockfish engine.

#### ✅ **Board Rendering (`board.py`)**
- Validates that the chessboard is rendered correctly.
- Checks that highlights are applied for selected squares, checks, and checkmates.

#### ✅ **Move Animation (`animation.py`)**
- Ensures smooth animation of chess pieces between squares.
- Mocks `pygame.display.flip()` to confirm that screen updates occur as expected during animations.

#### ✅ **Match History (`match_history_viewer.py`)**
- Confirms that match history is correctly saved to and loaded from file.
- Simulates user interactions for replaying matches.

#### ✅ **Game UI & Menu (`menu.py`, `main.py`)**
- Verifies that buttons render correctly and respond to user input.
- Simulates menu navigation and button click events.

### Running the Tests

To run all tests with the custom output messages, execute the following command:

```bash
python test.py
