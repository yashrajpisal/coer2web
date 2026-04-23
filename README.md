# Snake Game (Flask + JavaScript)

A beginner-friendly Snake game that runs in a web browser, built with a minimal Flask backend and plain JavaScript on the frontend.

## Folder Structure

```
.
├── app.py                  # Flask server
├── templates/
│   └── index.html          # Game page
├── static/
│   ├── css/
│   │   └── style.css       # Minimal styling
│   └── js/
│       └── game.js         # Snake game logic
└── README.md
```

## How to Run (Windows / Windsurf)

1. **Install Flask** (if you don't have it):
   ```bash
   pip install flask
   ```

2. **Run the Flask app**:
   ```bash
   python app.py
   ```

3. **Open your browser** and go to:
   ```
   http://127.0.0.1:5000
   ```

## How to Play

- Use the **Arrow Keys** to move the snake.
- Eat the red food to grow and increase your score.
- Avoid hitting the walls or your own tail.
- Press **Space** to restart after Game Over.

## Key Code Concepts

- **Flask (`app.py`)**: A single route (`/`) renders `index.html`.
- **Canvas (`game.js`)**: The game board is drawn on an HTML5 `<canvas>` element.
- **Game Loop**: `setTimeout` + `requestAnimationFrame` drive updates at ~10 FPS.
- **Collision Detection**: Simple grid-based checks for walls, food, and self-collision.
- **Input Buffering**: `nextVelocity` prevents the snake from reversing into itself in a single frame.