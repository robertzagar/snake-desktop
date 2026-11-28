import tkinter as tk
from tkinter import messagebox
from snake_game import SnakeGame, Direction

class SnakeGameGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.configure(bg='#111111')
        self.game = SnakeGame()
        self.setup_ui()

    def setup_ui(self) -> None:
        hud = tk.Frame(self.root, bg='#111111')
        hud.grid(row=0, column=0, sticky='ew', padx=10, pady=(10, 0))
        self.score_label = tk.Label(hud, text="Score: 0", fg='white', bg='#111111')
        self.score_label.pack(side='left', padx=(0, 12))
        self.high_score_label = tk.Label(hud, text="High: 0", fg='#ffd700', bg='#111111')
        self.high_score_label.pack(side='left', padx=(0, 12))
        self.speed_label = tk.Label(hud, text="Speed: 200ms", fg='#00ffff', bg='#111111')
        self.speed_label.pack(side='left')
        self.pause_btn = tk.Button(hud, text="Start", command=self.toggle_pause, bg='#222222', fg='white', relief='flat', padx=10)
        self.pause_btn.pack(side='right')

        self.canvas = tk.Canvas(self.root, width=400, height=400, bg='#111111', highlightthickness=0)
        self.canvas.grid(row=1, column=0, padx=10, pady=10)
        self.root.bind('<Key>', self.handle_key_press)

    def draw_grid(self) -> None:
        for i in range(21):
            self.canvas.create_line(i*20, 0, i*20, 400, fill='#222222')
            self.canvas.create_line(0, i*20, 400, i*20, fill='#222222')

    def draw_snake(self) -> None:
        for i, (x, y) in enumerate(self.game.get_snake_positions()):
            color = '#00FF00' if i == 0 else '#00AA00'
            self.canvas.create_oval(x*20+1, y*20+1, x*20+19, y*20+19, fill=color, outline='')

    def draw_food(self) -> None:
        fx, fy = self.game.get_food_position()
        self.canvas.create_oval(fx*20+1, fy*20+1, fx*20+19, fy*20+19, fill="#FF0000", outline="#CC0000")

    def update_hud(self) -> None:
        if self.game.score > self.game.high_score:
            self.game.update_high_score()
        self.score_label.config(text=f'Score: {self.game.score}')
        self.high_score_label.config(text=f'High: {self.game.high_score}')
        self.speed_label.config(text=f'Speed: {self.game.speed}ms')

    def toggle_pause(self) -> None:
        if self.game.is_game_over():
            return
        self.game.pause_resume()
        self.pause_btn.config(text="Start" if self.game.paused else "Pause")
        self.redraw_all()

    def handle_key_press(self, event: tk.Event) -> None:
        key = event.keysym.lower()
        dirs = {'up': Direction.UP, 'w': Direction.UP, 'down': Direction.DOWN, 's': Direction.DOWN,
                'left': Direction.LEFT, 'a': Direction.LEFT, 'right': Direction.RIGHT, 'd': Direction.RIGHT}
        if key in dirs:
            self.game.change_direction(dirs[key])
        elif key == 'p':
            self.toggle_pause()
        elif key == 'r':
            self.restart_game()

    def redraw_all(self) -> None:
        self.canvas.delete("all")
        self.draw_grid()
        self.draw_food()
        self.draw_snake()
        self.update_hud()
        if self.game.paused and not self.game.game_over:
            self.canvas.create_text(200, 200, text="PAUSED (Press Start or P)", fill="#FFD700", font=("Arial", 14, "bold"))

    def game_loop(self) -> None:
        if not self.game.paused and not self.game.game_over:
            self.game.update()
        self.redraw_all()
        if self.game.is_game_over():
            self.show_game_over()
        else:
            self.root.after(self.game.speed, self.game_loop)

    def restart_game(self) -> None:
        hs = self.game.high_score
        self.game.reset()
        self.game.high_score = hs
        self.game.paused = True
        self.pause_btn.config(text="Start")
        self.redraw_all()

    def show_game_over(self) -> None:
        self.canvas.create_text(200, 180, text="GAME OVER", fill='red', font=('Arial', 24, 'bold'))
        if messagebox.askquestion("Game Over", "Play again?") == 'yes':
            self.restart_game()
            self.game_loop()
        else:
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Snake Game")
    gui = SnakeGameGUI(root)
    gui.game_loop()
    root.mainloop()
