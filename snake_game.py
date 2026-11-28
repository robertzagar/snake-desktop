import random
from typing import List, Tuple, Optional
from enum import Enum

class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class SnakeGame:
    GRID_SIZE = (20, 20)
    INITIAL_SPEED = 200

    def __init__(self):
        self.snake: List[Tuple[int, int]] = [(10, 10), (10, 9), (10, 8)]
        self.direction: Direction = Direction.RIGHT
        self.food: Optional[Tuple[int, int]] = None
        self.score: int = 0
        self.game_over: bool = False
        self.paused: bool = True
        self.speed: int = self.INITIAL_SPEED
        self.high_score: int = 0  # Added high score tracking
        self.spawn_food()

    def move(self) -> bool:
        x, y = self.snake[0]
        dx, dy = self.direction.value
        new_x, new_y = x + dx, y + dy

        # Wall collision detection
        if not (0 <= new_x < self.GRID_SIZE[0] and 0 <= new_y < self.GRID_SIZE[1]):
            self.game_over = True
            return True

        # Self collision detection
        for segment in self.snake[1:]:
            if new_x == segment[0] and new_y == segment[1]:
                self.game_over = True
                return True

        # Food collision and growth
        if (new_x, new_y) == self.food:
            self.spawn_food()
            self.score += 1
        else:
            self.snake.pop()

        self.snake.insert(0, (new_x, new_y))
        return False

    def change_direction(self, new_dir: Direction) -> None:
        if new_dir.value == (-self.direction.value[0], -self.direction.value[1]):
            return
        self.direction = new_dir

    def spawn_food(self) -> None:
        while True:
            x = random.randint(0, self.GRID_SIZE[0] - 1)
            y = random.randint(0, self.GRID_SIZE[1] - 1)
            if (x, y) not in self.snake:
                self.food = (x, y)
                break

    def check_collision(self) -> bool:
        head_x, head_y = self.snake[0]
        if not (0 <= head_x < self.GRID_SIZE[0] and 0 <= head_y < self.GRID_SIZE[1]):
            return True
        for segment in self.snake[1:]:
            if head_x == segment[0] and head_y == segment[1]:
                return True
        return False

    def grow_snake(self) -> None:
        if not self.snake:
            return
        last_segment = self.snake[-1]
        self.snake.append((last_segment[0], last_segment[1]))

    def update_speed(self) -> None:
        multiplier = 1 + (self.score // 10)
        self.speed = max(10, 200 // multiplier)

    def pause_resume(self) -> None:
        self.paused = not self.paused

    def reset(self) -> None:
        self.snake = [(10, 10), (10, 9), (10, 8)]
        self.direction = Direction.RIGHT
        self.food = None
        self.score = 0
        self.game_over = False
        self.paused = False
        self.high_score = 0  # Reset high score
        self.spawn_food()

    def update_high_score(self) -> None:
        if self.score > self.high_score:
            self.high_score = self.score

    def update(self) -> None:
        if not self.paused and not self.game_over:
            self.move()
            self.update_speed()

    def is_game_over(self) -> bool:
        return self.game_over

    def get_snake_positions(self) -> List[Tuple[int, int]]:
        return self.snake

    def get_food_position(self) -> Optional[Tuple[int, int]]:
        return self.food
