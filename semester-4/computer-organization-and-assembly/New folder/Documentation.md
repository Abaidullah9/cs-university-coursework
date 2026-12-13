# Chess Game in MASM Assembly

## Abstract

This project implements a fully functional chess game using MASM assembly language. The application features a UI with a graphical 8x8 grid representing the chessboard, complete with pieces rendered in ASCII or bitmap. The game supports standard chess moves as well as special moves such as castling, en passant, and pawn promotion. The project emphasizes low-level programming techniques, bitwise logic, and efficient memory management to simulate chess logic and interactions.

## Introduction

Chess is a classic two-player strategy game that challenges players to think ahead and control the board using various pieces with unique movements. Implementing a chess game in assembly language provides an opportunity to explore hardware-level programming, graphics rendering, and real-time input handling.

This project focuses on:
- Drawing a dynamic chessboard and pieces using a console or graphical interface.
- Handling player input through keyboard or mouse.
- Enforcing the rules of chess.
- Providing an engaging gameplay experience with minimal resources.

## Problem Statement

Creating an interactive chess game in assembly language presents unique challenges due to the complexity of piece logic, special moves, and the limitations of low-level programming environments. The lack of built-in high-level libraries requires manual management of rendering, state tracking, and user interaction.

## Objectives

1. **Graphical Chessboard:**
   Display a real-time 8x8 chessboard with visible boxes and distinguishable pieces.
2. **Piece Movement:**
   Support valid moves for all pieces (pawn, rook, knight, bishop, queen, king).
3. **Special Moves:**
   Implement castling, en passant, and pawn promotion.
4. **Turn-Based Play:**
   Alternate moves between white and black.
5. **Check/Checkmate Logic:**
   Detect check and checkmate conditions.
6. **User Input Handling:**
   Accept player input to select and move pieces.
7. **Modular Code Design:**
   Maintain clear separation between board rendering, input handling, and move validation logic.

## Tools and Technologies

- **[MASM32](https://learn.microsoft.com/en-us/cpp/assembler/masm/masm-for-x64):** Macro Assembler for low-level coding and performance.
- **[ABitmapped Pieces]:** To display pieces and board layout in a grid format.
- **[Microsoft Visual Studio Code]:** For writing assembly source code.

## Vision

To design a robust, educational, and interactive chess game that showcases the capabilities of assembly language in real-time strategy games, while encouraging deeper understanding of system-level programming.

## Scope and Features

### Game Features

1. **UI with Boxed Grid:**
   The chessboard is rendered as an 8x8 grid with box outlines and piece indicators.
2. **Standard Piece Moves:**
   Each piece (pawn, rook, knight, etc.) follows the correct movement rules.
3. **Special Moves:**
   - **Castling**: Performed under specific conditions between the king and rook.
   - **En Passant**: Executed by pawns in a specific scenario.
   - **Promotion**: Pawn reaching the last row can become a queen, rook, knight, or bishop.
4. **Move Validation:**
   Illegal moves are blocked and feedback is provided.
5. **Player Turn Alternation:**
   Players switch turns after each valid move.
6. **Win Conditions:**
   The game detects check and checkmate, ending appropriately.
Perfect! Here are **use cases** for your **MASM Assembly Chess Game**, formatted exactly like your example:

---

### Use Case 1: Start Game

#### Primary Actors
- Player 1 (White)
- Player 2 (Black)

#### Goal
To start a new chess game with the board initialized and players ready to make moves.

#### Precondition
The program is launched, and both players are ready.

#### Postcondition
The chessboard is displayed, pieces are placed in their starting positions, and it's White's turn to move.

#### Trigger
The user selects "New Game" or the application is started.

#### Basic Flow
- The system loads necessary assets (UI, piece symbols, board layout).
- The 8x8 chessboard is drawn using boxes in a graphical/text-based interface.
- All pieces are placed at their default starting positions.
- The system highlights that it's Player 1's (White) turn.

#### Alternative Flow
- None

#### Quality Requirements
- The board should be visually distinguishable with clear grid lines.
- Pieces should be positioned accurately and identified correctly.
- The game should load quickly without delays.

#### Exception Flow
- If resources fail to load (e.g., corrupted piece sprites or invalid memory), display an error message and terminate safely.

---

### Use Case 2: Make a Move

#### Primary Actors
- Active Player (White or Black)

#### Goal
To allow a player to make a legal move with one of their pieces.

#### Precondition
It must be the active player’s turn, and the selected piece must belong to them.

#### Postcondition
The piece is moved to the new position, and the turn passes to the other player.

#### Trigger
The user selects a piece and a destination square.

#### Basic Flow
- The system waits for input from the active player.
- The player selects a piece and a destination.
- The system validates the move.
- If valid, the move is executed and the board is updated.
- The system checks for check, checkmate, or stalemate.
- The turn passes to the next player.

#### Alternative Flow
- If the selected piece has no valid moves, prompt the player to choose another.
- If the move is invalid, show an error message and prompt the player again.

#### Quality Requirements
- Move validation must follow standard chess rules.
- Illegal moves must be prevented and explained clearly.
- The UI must reflect the move instantly and accurately.

#### Exception Flow
- If a player tries to move an opponent's piece, an error message is shown and no action is taken.

---

### Use Case 3: Special Move – Castling

#### Primary Actors
- Active Player (White or Black)

#### Goal
To allow the king and rook to perform a castling move under legal conditions.

#### Precondition
- Neither the king nor the rook involved has moved.
- There are no pieces between them.
- The king is not in check, does not move through check, and does not end in check.

#### Postcondition
The king and rook are moved to their castling positions, and the turn ends.

#### Trigger
The player attempts to castle by selecting the king and indicating a castling move.

#### Basic Flow
- The system detects the castling intent (based on king movement and rook position).
- It checks all conditions for legality.
- If valid, the king and rook are moved accordingly.
- Turn switches to the next player.

#### Alternative Flow
- If castling conditions are not met, reject the move and prompt the player.

#### Quality Requirements
- Castling logic must handle all legal constraints.
- Move must visually update both pieces on the board in one action.
- Clear indication of castling (e.g., message or animation) should be displayed.

#### Exception Flow
- If castling is attempted while the king is in check or will pass through check, the move is blocked with an explanation.


---

### Use Case 4: Pawn Promotion

#### Primary Actors
- Active Player (White or Black)

#### Goal
To allow a pawn that reaches the opposite end of the board to be promoted to a higher-value piece.

#### Precondition
A pawn must reach the final rank (8th rank for White, 1st rank for Black).

#### Postcondition
The pawn is replaced with a Queen, Rook, Bishop, or Knight as chosen by the player.

#### Trigger
The player moves a pawn to the last rank.

#### Basic Flow
- The system detects a pawn has reached the promotion rank.
- A prompt appears allowing the player to choose a piece (Queen, Rook, Bishop, Knight).
- The player selects the desired piece.
- The pawn is replaced with the selected piece.
- The board is updated, and the turn ends.

#### Alternative Flow
- If no choice is made within a time limit, the pawn is automatically promoted to a Queen (default behavior).

#### Quality Requirements
- The selection prompt must be clear and allow input via keyboard or interface.
- The promoted piece should function correctly with its own movement rules.

#### Exception Flow
- If the system cannot render the new piece due to memory or display issues, show a fallback icon and log the error.

---

### Use Case 5: Check and Checkmate Detection

#### Primary Actors
- System
- Active Player

#### Goal
To detect when a king is under threat (check) or when the game ends in checkmate.

#### Precondition
The game is in progress, and a move is made.

#### Postcondition
The system displays "Check" or "Checkmate" as appropriate.

#### Trigger
A player completes a move.

#### Basic Flow
- The system evaluates the move's result.
- It checks whether the opposing king is under attack (check).
- If in check, the system displays a message and highlights the threat.
- If the king has no legal escape, the system declares checkmate and ends the game.
- The winning player is announced.

#### Alternative Flow
- If it's a stalemate (no legal move but not in check), the game ends in a draw.

#### Quality Requirements
- The system must detect check and checkmate accurately using all standard chess rules.
- UI must clearly notify players when check or checkmate occurs.
- Highlight threats to the king to aid understanding.

#### Exception Flow
- If a logic bug causes false check/checkmate detection, notify via debug output and allow manual override for testing purposes.

---
