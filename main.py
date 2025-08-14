import tkinter as tk
import Screens.app_screen as ap


# root = tk.Tk()
# root.title("Space Invaders - Python")

# def move_b():
#     canvas.move(b, 0, 1)
#     root.after(25, move_b)

# canvas = tk.Canvas(root, width=800, height=500, bg="black")
# canvas.pack()

# #
# a = canvas.create_rectangle(0, 0, 10, 10, fill='red')
# b = canvas.create_rectangle(0, 0, 20, 20, fill='blue')

# move_b()

# root.mainloop()

root = ap.AppScreen()

root.mainloop()
