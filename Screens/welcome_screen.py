import tkinter as tk

class WelcomeScreen(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, width=parent.width, height=parent.height, bg = parent.bg)
        self.pack_propagate(False)
        self.name = self

        tk.Label(self, text="Welcome to Space Invaders",
                 font=(parent.text_title_font, parent.text_title_size),
                 fg = parent.fg, bg = parent.bg).pack(pady=10)
    
    