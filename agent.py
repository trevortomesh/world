class Agent:
    def __init__(self, name, symbol, x, y):
        self.name = name
        self.symbol = symbol
        self.x = x
        self.y = y

    def move(self, world):
        # Example: random movement
        import random
        dx, dy = random.choice([(0,1), (1,0), (0,-1), (-1,0)])
        new_x = max(0, min(world.width - 1, self.x + dx))
        new_y = max(0, min(world.height - 1, self.y + dy))
        self.x, self.y = new_x, new_y
