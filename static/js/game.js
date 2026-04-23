/**
 * Snake Game Logic
 * Uses HTML5 Canvas and plain JavaScript (no external libraries).
 * Handles snake movement, food spawning, collision detection, scoring, and keyboard controls.
 */

// --- Configuration ---
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
const scoreElement = document.getElementById('score');
const gameOverText = document.getElementById('gameOverText');

const gridSize = 20;           // Size of one grid cell in pixels
const tileCountX = canvas.width / gridSize;   // Number of columns
const tileCountY = canvas.height / gridSize;  // Number of rows

// --- Game State ---
let snake = [];        // Array of {x, y} segments
let food = { x: 0, y: 0 };
let velocity = { x: 0, y: 0 };  // Current movement direction
let nextVelocity = { x: 0, y: 0 }; // Buffer for next direction (prevents 180° turns in one frame)
let score = 0;
let gameRunning = false;
let gameLoopId = null;

// --- Initialization ---
function initGame() {
    // Start snake in the middle, moving right
    snake = [
        { x: 10, y: 10 },
        { x: 9, y: 10 },
        { x: 8, y: 10 }
    ];
    velocity = { x: 1, y: 0 };
    nextVelocity = { x: 1, y: 0 };
    score = 0;
    scoreElement.textContent = score;
    gameOverText.classList.add('hidden');
    placeFood();
    gameRunning = true;

    // Start the game loop if not already running
    if (!gameLoopId) {
        gameLoop();
    }
}

// --- Game Loop ---
function gameLoop() {
    if (!gameRunning) return;

    update();
    draw();

    // Run at roughly 10 frames per second (100ms per frame)
    gameLoopId = setTimeout(() => {
        requestAnimationFrame(gameLoop);
    }, 100);
}

// --- Update Logic ---
function update() {
    // Apply buffered direction
    velocity = { ...nextVelocity };

    // Calculate new head position
    const head = { x: snake[0].x + velocity.x, y: snake[0].y + velocity.y };

    // 1. Wall collision detection
    if (head.x < 0 || head.x >= tileCountX || head.y < 0 || head.y >= tileCountY) {
        endGame();
        return;
    }

    // 2. Self collision detection
    for (let i = 0; i < snake.length; i++) {
        if (head.x === snake[i].x && head.y === snake[i].y) {
            endGame();
            return;
        }
    }

    // Move snake: add new head
    snake.unshift(head);

    // 3. Food collision detection
    if (head.x === food.x && head.y === food.y) {
        score++;
        scoreElement.textContent = score;
        placeFood();
        // Don't pop the tail, so the snake grows
    } else {
        // Remove tail to maintain length
        snake.pop();
    }
}

// --- Drawing ---
function draw() {
    // Clear the canvas
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Draw the food
    ctx.fillStyle = '#ff4444';
    ctx.fillRect(food.x * gridSize, food.y * gridSize, gridSize - 2, gridSize - 2);

    // Draw the snake
    ctx.fillStyle = '#00ff00';
    for (let segment of snake) {
        ctx.fillRect(segment.x * gridSize, segment.y * gridSize, gridSize - 2, gridSize - 2);
    }

    // Highlight the head slightly differently
    ctx.fillStyle = '#66ff66';
    ctx.fillRect(snake[0].x * gridSize, snake[0].y * gridSize, gridSize - 2, gridSize - 2);
}

// --- Helpers ---
function placeFood() {
    // Pick a random grid cell that is NOT occupied by the snake
    let valid = false;
    while (!valid) {
        food.x = Math.floor(Math.random() * tileCountX);
        food.y = Math.floor(Math.random() * tileCountY);

        valid = true;
        // Check against every snake segment
        for (let segment of snake) {
            if (segment.x === food.x && segment.y === food.y) {
                valid = false;
                break;
            }
        }
    }
}

function endGame() {
    gameRunning = false;
    gameOverText.classList.remove('hidden');
    clearTimeout(gameLoopId);
    gameLoopId = null;
}

// --- Input Handling ---
document.addEventListener('keydown', (event) => {
    // Prevent default arrow key scrolling
    if (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", " "].includes(event.key)) {
        event.preventDefault();
    }

    // Restart on Space if game is over
    if (event.key === " " && !gameRunning) {
        initGame();
        return;
    }

    // Ignore input if game hasn't started or is over
    if (!gameRunning) return;

    switch (event.key) {
        case 'ArrowUp':
            if (velocity.y !== 1) { // Prevent reversing directly into yourself
                nextVelocity = { x: 0, y: -1 };
            }
            break;
        case 'ArrowDown':
            if (velocity.y !== -1) {
                nextVelocity = { x: 0, y: 1 };
            }
            break;
        case 'ArrowLeft':
            if (velocity.x !== 1) {
                nextVelocity = { x: -1, y: 0 };
            }
            break;
        case 'ArrowRight':
            if (velocity.x !== -1) {
                nextVelocity = { x: 1, y: 0 };
            }
            break;
    }
});

// --- Start the game on page load ---
initGame();
