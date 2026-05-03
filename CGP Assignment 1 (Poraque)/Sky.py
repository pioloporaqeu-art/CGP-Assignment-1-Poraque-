import tkinter as tk

root = tk.Tk()
root.title("Bird in the Sky")

canvas = tk.Canvas(root, width=500, height=400, bg="skyblue")
canvas.pack()

canvas.create_oval(380, 30, 460, 110, fill="yellow")

canvas.create_oval(50, 50, 120, 100, fill="white")
canvas.create_oval(80, 40, 150, 100, fill="white")
canvas.create_oval(110, 50, 180, 100, fill="white")

canvas.create_line(200, 150, 220, 130, width=2)
canvas.create_line(220, 130, 240, 150, width=2)

canvas.create_line(260, 170, 280, 150, width=2)
canvas.create_line(280, 150, 300, 170, width=2)

canvas.create_rectangle(0, 300, 500, 400, fill="green")

canvas.create_text(250, 380, text="Poraque, Piolo P.", font=("Arial", 12))

root.mainloop()