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
- **Animated Chessboard**: Players will witness pieces engaging in battle, with detailed animations that depict each move and interaction.
- **Kill Animations**: Special animations will highlight when a piece is captured, adding a cinematic touch to the gameplay. Each kill animation will be unique with respect to the piece which is being captured. 

### User Interaction

- **Input**: User input will be captured via mouse clicks to move chess pieces.
- **Output**: The game will respond with real-time updates to the chessboard, showcasing piece movements and animated captures.

### Navigation Diagram
![Navigation diagram](images/navigation_diagram.png)

### Screen Layouts
#### Main Menu
![Screen layout](images/main_menu.png)

#### Game Screen
![Screen layout](images/game_screen.png)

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

    %% Config holds application constants
    class Config {
        <<static>>
        +SQUARE_SIZE: int
        +LIGHT_BROWN: tuple
        +DARK_BROWN: tuple
        +ANIMATION_SPEED: int
        +HIGHLIGHT_COLOR: tuple
        +MENU_BACKG_COLOR: tuple
    }

    %% Board corresponds to board.py and is responsible for drawing the board
    class Board {
        +draw_board(screen, board, selected_square, last_move_square)
    }

    %% Pieces corresponds to pieces.py and manages piece images and drawing
    class Pieces {
        -piece_images: dict
        +load_pieces()
        +draw_pieces(screen, board)
    }

    %% Animation corresponds to animation.py and handles move animations
    class Animation {
        +animate_move(screen, start_square, end_square, piece_key, board)
    }

    %% ChessGame corresponds to chess_game.py as an alternative game engine implementation
    class ChessGame {
        +init_game()
        +draw_board(screen)
        +draw_pieces(screen, board)
        +animate_move(screen, start_square, end_square, piece_key, board)
        +main()
    }

    %% Main corresponds to main.py and implements the primary game loop, composing core components.
    class Main {
        +run_game_loop()
    }

    %% UIComponent defines a common interface for UI elements (inheritance)
    class UIComponent {
        <<abstract>>
        +draw(screen)
    }

    %% Button represents a clickable UI element (from menu.py)
    class Button {
        +drawButton(screen, x, y, text)
    }

    %% Menu represents the main menu and owns its buttons
    class Menu {
        +drawMenu()
        -buttons: List~Button~
    }

    %% Inheritance: UIComponent is the base for all UI elements.
    UIComponent <|-- Button
    UIComponent <|-- Menu

    %% Composition: Main composes the core game components.
    Main *-- Board : composes
    Main *-- Pieces : composes
    Main *-- Animation : composes

    %% Aggregation: Main uses a Menu (menu can exist independently).
    Main o-- Menu : aggregates

    %% Composition: Menu owns (composes) Button instances.
    Menu *-- Button : composes

    %% Associations: Modules use configuration constants.
    ChessGame --> Config : uses
    Board --> Config : uses
    Pieces --> Config : uses
    Animation --> Config : uses
    Menu --> Config : uses
```
 

 
 > ## Final deliverable
 > All group members will give a demo to the reader during lab time. ou should schedule your demo on Calendly with the same reader who took your second scrum meeting. The reader will check the demo and the project GitHub repository and ask a few questions to all the team members. 
 > Before the demo, you should do the following:
 > * Complete the sections below (i.e. Screenshots, Installation/Usage, Testing)
 > * Plan one more sprint (that you will not necessarily complete before the end of the quarter). Your In-progress and In-testing columns should be empty (you are not doing more work currently) but your TODO column should have a full sprint plan in it as you have done before. This should include any known bugs (there should be some) or new features you would like to add. These should appear as issues/cards on your Project board.
 > * Make sure your README file and Project board are up-to-date reflecting the current status of your project (e.g. any changes that you have made during the project such as changes to your class diagram). Previous versions should still be visible through your commit history.
>  * Each team member should also submit the Peer Evaluation Form on Canvas for this final phase. In this form, you need to fill in the names of all team members, the percentage of work contributed by each member for the final phase, and a description of their contributions. Remember that each team member should submit the form individually.
 
 ## Screenshots
 > Screenshots of the input/output after running your application
 ## Installation/Usage
 > Instructions on installing and running your application
 ## Testing
 > How was your project tested/validated? If you used CI, you should have a "build passing" badge in this README.
 
