import tkinter as tk
from Screens import *

class AppScreen(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Space Invaders - Python")
        self.width = 800
        self.height = 500
        self.bg = "black"
        self.fg = "white"

        self.text_title_size = int(self.width / 20)
        self.text_font = "Papyrus"
        self.text_button_size = int(self.width / 40)
        self.text_normal_size = 20

        self.frames = {}

        self.welcome_screen = WelcomeScreen(self)

        # Add frames
        for F in (WelcomeScreen, WelcomeScreen):
            page_name = F.__name__
            frame = F(parent=self)
            self.frames[page_name] = frame

        self.update()
        self.show_frame("WelcomeScreen")

    def show_frame(self, name):
        # Cache l’écran actuel
        for frame in self.frames.values():
            frame.pack_forget()

        # Affiche le nouvel écran
        self.frames[name].pack(fill="both", expand=True)

    def update_window_size(self, width, height):
        if width:
            self.width = width
        if height:
            self.height = height

        # Add moodifying frame size



    def run(self):
        self.mainloop()