def Entity():
    def __init__(self, x, y, width, height, type, speed, health, damage, sprite, color, canvas):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.type = type
        self.speed = speed
        self.health = health
        self.damage = damage
        self.sprite = sprite
        self.color = color
        self.canvas = canvas

        self.alive = True
        self.canvas_id = None

        if self.sprite:
            self.canvas_id = self.canvas.create_image(
                self.x, self.y, anchor="nw", image = self.sprite
            )
        else:
            self.canvas_id = self.create_rectangle(
                self.x, self.y,
                self.x + self.width,
                self.y + self.height,
                fill = self.color
            )

    # Draw the entity on the game canvas.
    def draw(self, canvas):
        if not self.alive or not self.canvas_id:
            return
        if self.sprite:
            self.canvas.coords(self.canvas, self.x, self.y)
        else:
            self.canvas.coords(
                self.canvas_id,
                self.x, self,y,
                self.x + self.width,
                self.y + self.height
            )

    # Check if entity is alive.
    def is_alive(self):
        return self.alive
    
    # Delete the entity
    def destroy(self):
        self.alive = False
        if self.canvas_id:
            self.canvas.delete(self.canvas_id)
            self.canvas_id = None
    
    # Look for collision between self and another entity.
    def is_collision(self, other):
        return (
            self.x < other.x + other.width  and
            self.x + self.width > other.x   and
            self.y < other.y + other.height and
            self.y + self.height > other.y
        )
    
    # Change the position of the entity so that it can move.
    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    # Reduce health point when taking damage.
    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.destroy()
    