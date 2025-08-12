import entity
import keyboard

def player():
    def __init__(self):
        self.entity = entity()

    def player_movement(self):
        if keyboard.is_pressed('left'):
            self.entity.move(dx = -self.entity.speed)
        elif keyboard.is_pressed('right'):
            self.entity.move(dx = self.entity.speed)

    
    # Define player behavior with each loop.
    def update(game):
        player_movement()


    # # Check for input to open menu
    # def input_menu(game):
    #     try:
    #         if keyboard.is_pressed('esc'):
    #             game.pause()
    #             game.open_menu()
    #     except:
    #         return