import tkinter as tk
import random

# Game constants
WIDTH = 400
HEIGHT = 600
BASKET_SPEED = 20
ITEM_SPEED = 5

class MakeupGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Catch the Makeup!")
        self.root.resizable(False, False)

        # Canvas
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="pink")
        self.canvas.pack()

        # Basket
        self.basket = self.canvas.create_rectangle(WIDTH//2 - 40, HEIGHT - 30, WIDTH//2 + 40, HEIGHT - 10, fill="purple")
        
        # Items (falling makeup)
        self.items = []
        self.item_types = ["red", "blue", "gold"]  # lipstick, brush, compact

        # Score and lives
        self.score = 0
        self.missed = 0
        self.score_text = self.canvas.create_text(60, 20, text="Score: 0", font=("Arial", 16), fill="white")
        self.lives_text = self.canvas.create_text(WIDTH - 70, 20, text="Lives: 3", font=("Arial", 16), fill="white")

        # Controls
        self.root.bind("<Left>", self.move_left)
        self.root.bind("<Right>", self.move_right)

        # Start the game loop
        self.running = True
        self.spawn_item()
        self.update_game()

    def move_left(self, event):
        self.canvas.move(self.basket, -BASKET_SPEED, 0)

    def move_right(self, event):
        self.canvas.move(self.basket, BASKET_SPEED, 0)

    def spawn_item(self):
        if self.running:
            x = random.randint(20, WIDTH - 20)
            color = random.choice(self.item_types)
            item = self.canvas.create_oval(x - 15, 0, x + 15, 30, fill=color, outline="")
            self.items.append(item)
            # Spawn every 2 seconds
            self.root.after(2000, self.spawn_item)

    def update_game(self):
        if self.running:
            # Move items
            for item in self.items[:]:
                self.canvas.move(item, 0, ITEM_SPEED)
                x1, y1, x2, y2 = self.canvas.coords(item)

                # Check for catch
                if y2 >= HEIGHT - 30:
                    basket_coords = self.canvas.coords(self.basket)
                    if self.overlap(self.canvas.coords(item), basket_coords):
                        self.score += 1
                        self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")
                        self.canvas.delete(item)
                        self.items.remove(item)
                    elif y2 >= HEIGHT:
                        self.missed += 1
                        self.canvas.itemconfig(self.lives_text, text=f"Lives: {3 - self.missed}")
                        self.canvas.delete(item)
                        self.items.remove(item)
                        if self.missed >= 3:
                            self.game_over()

            # Repeat game loop
            self.root.after(50, self.update_game)

    def overlap(self, r1, r2):
        x1, y1, x2, y2 = r1
        a1, b1, a2, b2 = r2
        return not (x2 < a1 or x1 > a2 or y2 < b1 or y1 > b2)

    def game_over(self):
        self.running = False
        self.canvas.create_text(WIDTH//2, HEIGHT//2, text="GAME OVER", font=("Arial", 40), fill="red")

# Run the game
root = tk.Tk()
MakeupGame(root)
root.mainloop()
