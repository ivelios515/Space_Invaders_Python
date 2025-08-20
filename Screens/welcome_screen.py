import tkinter as tk

class WelcomeScreen(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, width=parent.width, height=parent.height, bg = parent.bg)
        self.pack_propagate(False)
        self.name = self

        self.grid_configuration()

        # Add canvas for buttons
        self.canvas = tk.Canvas(self, width=parent.width, height=parent.height, bg=parent.bg, highlightbackground="black")
        self.canvas.grid(row=0,column=0, rowspan=4, sticky="s")

        # Add screen title
        self.canvas.create_text(parent.width/2, parent.text_title_size*2, text="Welcome to Space Invaders",
                                font=(parent.text_font, parent.text_title_size),
                                fill=parent.fg, anchor="center")

        # Add buttons
        self.button_settings = tk.Button(self, text="SETTINGS", anchor="center",
                                         font=(parent.text_font, parent.text_button_size),
                                         bg=parent.bg, fg="cyan",
                                         command=lambda:
                                         self.parent.show_frame("SettingsScreen"))
        self.button_settings.place(relx=.2, rely=.60, anchor="center")
        
        self.button_play = tk.Button(self, text="PLAY", anchor="center",
                                     font=(parent.text_font, parent.text_button_size),
                                     bg=parent.bg, fg="orangered",
                                     command=lambda:
                                     self.parent.show_frame("GameScreen"))
        self.button_play.place(relx=.5, rely=.60, anchor="center")

        self.button_scores = tk.Button(self, text="SCORES", anchor="center",
                                       font=(parent.text_font, parent.text_button_size),
                                       bg=parent.bg, fg="lime",
                                       command=lambda:
                                       self.parent.show_frame("ScoresScreen"),)
        self.button_scores.place(relx=.80, rely=.60, anchor="center")

        # Give time to generate window, then update button size.
        self.after(50,self.update_button_size)

    # Configure the grid to specific size
    def grid_configuration(self):
        self.grid_rowconfigure(0, weight=1) # Title
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=2) # Buttons
        self.grid_rowconfigure(3, weight=1)

        self.grid_columnconfigure(0, weight=1)

    # Update the button size to fit screen size
    def update_button_size(self):
        for btn in [self.button_settings, self.button_play, self.button_scores]:
            btn.place(height=int(self.canvas.winfo_height()/4),
                      width=int(self.canvas.winfo_width()/4))


