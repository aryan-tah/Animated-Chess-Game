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

 > ## Phase III
 > You will need to schedule a check-in for the second scrum meeting with the same reader you had your first scrum meeting with (using Calendly). Your entire team must be present. This meeting will occur on week 8 during lab time.
 
 > BEFORE the meeting you should do the following:
 > * Update your class diagram from Phase II to include any feedback you received from your TA/grader.
 > * Considering the SOLID design principles, reflect back on your class diagram and think about how you can use the SOLID principles to improve your design. You should then update the README.md file by adding the following:
 >   * A new class diagram incorporating your changes after considering the SOLID principles.
 >   * For each update in your class diagram, you must explain in 3-4 sentences:
 >     * What SOLID principle(s) did you apply?
 >     * How did you apply it? i.e. describe the change.
 >     * How did this change help you write better code?
 > * Perform a new sprint plan like you did in Phase II.
 > * Make sure that your README file (and Project board) are up-to-date reflecting the current status of your project and the most recent class diagram. Previous versions of the README file should still be visible through your commit history.
>  * Each team member should also submit the Peer Evaluation Form on Canvas for phase III. In this form, you need to fill in the names of all team members, the percentage of work contributed by each member for phase III, and a description of their contributions. Remember that each team member should submit the form individually.
 
> During the meeting with your reader you will discuss: 
 > * How effective your last sprint was (each member should talk about what they did)
 > * Any tasks that did not get completed last sprint, and how you took them into consideration for this sprint
 > * Any bugs you've identified and created issues for during the sprint. Do you plan on fixing them in the next sprint or are they lower priority?
 > * What tasks you are planning for this next sprint.

 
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
 
