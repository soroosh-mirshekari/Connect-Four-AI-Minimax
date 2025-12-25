# Connect Four with Adversarial AI  
Minimax Search with Alpha–Beta Pruning

## Overview
This project implements the classic Connect Four game augmented with an artificial
intelligence agent based on adversarial search. The AI is designed to make strategic
decisions using the Minimax algorithm enhanced with alpha–beta pruning.

The project emphasizes algorithmic reasoning, heuristic evaluation, and the practical
challenges of implementing game-playing AI systems.

## Objective
The main objectives of this project are to:
- implement the complete game logic of Connect Four,
- design an AI agent capable of strategic decision-making,
- apply adversarial search techniques to competitive environments,
- balance playing strength with computational efficiency.

## Approach
The development process is structured into three main components:
- core game mechanics, including board representation, move validation, and win detection
  across horizontal, vertical, and diagonal configurations,
- an adversarial AI agent using recursive Minimax search,
- performance optimization through alpha–beta pruning to reduce unnecessary exploration.

A heuristic evaluation function is designed to score intermediate board states, taking
into account positional advantages, offensive opportunities, and defensive blocking.

## Key Concepts
adversarial search • minimax algorithm • alpha–beta pruning •
heuristic evaluation • game state representation • decision-making under uncertainty

## Challenges
Key challenges addressed in this project include:
- correctly implementing recursive Minimax logic with alternating maximizing and
  minimizing players,
- designing an effective heuristic evaluation function that balances offense and defense,
- integrating search depth limits to maintain responsiveness,
- debugging and validating complex recursive decision paths.

## How to Run
1. Install required Python dependencies  
2. Run the main script:
   ```bash
   python main.py
