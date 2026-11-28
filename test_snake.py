import unittest
from snake_game import SnakeGame, Direction

class TestSnakeGame(unittest.TestCase):

    def setUp(self) -> None:
        self.game = SnakeGame()

    def test_initial_state(self) -> None:
        game = SnakeGame()
        self.assertEqual(game.snake, [(10, 10), (10, 9), (10, 8)])
        self.assertEqual(game.direction, Direction.RIGHT)
        self.assertEqual(game.score, 0)
        self.assertFalse(game.game_over)
        self.assertTrue(game.food is not None)
        self.assertNotIn(game.food, game.snake)

    def test_direction_reversal_prevention(self) -> None:
        game = SnakeGame()
        game.change_direction(Direction.LEFT)
        self.assertEqual(game.direction, Direction.RIGHT)
        
        game.change_direction(Direction.UP)
        self.assertEqual(game.direction, Direction.UP)
        
        game.change_direction(Direction.RIGHT)
        self.assertEqual(game.direction, Direction.RIGHT)
        
        game.change_direction(Direction.DOWN)
        self.assertEqual(game.direction, Direction.DOWN)

    def test_food_spawn(self) -> None:
        game = SnakeGame()
        for _ in range(100):
            game.spawn_food()
            food_x, food_y = game.food
            self.assertTrue(0 <= food_x < 20)
            self.assertTrue(0 <= food_y < 20)
            for segment in game.snake:
                self.assertNotEqual((segment[0], segment[1]), (food_x, food_y))

    def test_eat_food_growth(self) -> None:
        game = SnakeGame()
        initial_length = len(game.snake)
        initial_score = game.score
        food_pos = (10, 11)
        game.food = food_pos

        # Move snake to food position
        game.change_direction(Direction.DOWN)
        game.move()
        self.assertEqual(len(game.snake), initial_length + 1)
        self.assertEqual(game.score, initial_score + 1)
        self.assertNotEqual(game.food, food_pos)

    def test_wall_collision(self) -> None:
        game = SnakeGame()
        game.snake = [(0, 10)]
        game.change_direction(Direction.LEFT)
        game.move()
        self.assertTrue(game.game_over)
        self.assertEqual(game.snake, [(0, 10)])
        self.assertEqual(game.score, 0)

    def test_self_collision(self) -> None:
        game = SnakeGame()
        # Grow snake to length 5
        for _ in range(4):
            game.spawn_food()
            game.change_direction(Direction.RIGHT)
            game.move()
        # Move head into body (position [1,0] into [0,0])
        initial_score = game.score
        initial_positions = game.snake[:]
        game.change_direction(Direction.LEFT)
        game.move()
        self.assertTrue(game.game_over)
        self.assertEqual(game.snake, initial_positions)
        self.assertEqual(game.score, initial_score)

    def test_game_reset(self) -> None:
        # Trigger game over by causing collision
        self.game.snake = [(10, 10), (9, 10), (8, 10)]
        self.game.direction = Direction.LEFT
        self.game.move()  # Should set game_over to True

        # Verify game is over before reset
        self.assertTrue(self.game.game_over)

        # Reset the game
        self.game.reset()

        # Verify snake position and direction after reset
        self.assertEqual(self.game.snake, [(10, 10), (10, 9), (10, 8)])
        self.assertEqual(self.game.direction, Direction.RIGHT)

        # Verify score is reset to 0
        self.assertEqual(self.game.score, 0)

        # Verify high score is reset to 0
        self.assertEqual(self.game.high_score, 0)

        # Verify food reappears at a valid position (not overlapping with snake)
        food_pos = self.game.food
        self.assertNotIn(food_pos, self.game.snake)

if __name__ == "__main__":
    unittest.main()
