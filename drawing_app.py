import tkinter as tk
from tkinter import filedialog, messagebox

lines = []  # for undo
current_line = []

def start_draw(event):
    global last_x, last_y, current_line
    last_x, last_y = event.x, event.y
    current_line = []

def draw(event):
    global last_x, last_y, current_line
    if eraser_mode:
        color = "white"
        width = pen_size * 2
    else:
        color = current_color
        width = pen_size
    
    item = canvas.create_line(last_x, last_y, event.x, event.y,
                              fill=color, width=width, capstyle=tk.ROUND)
    current_line.append(item)
    last_x, last_y = event.x, event.y

def end_draw(event):
    if current_line:
        lines.append(current_line[:])

def clear_canvas():
    canvas.delete("all")
    lines.clear()

def undo():
    if lines:
        last_stroke = lines.pop()
        for item in last_stroke:
            canvas.delete(item)

def change_color(color):
    global current_color, eraser_mode
    current_color = color
    eraser_mode = False

def toggle_eraser():
    global eraser_mode
    eraser_mode = not eraser_mode

def change_size(size):
    global pen_size
    pen_size = size

def save_drawing():
    file = filedialog.asksaveasfilename(defaultextension=".ps",
                                        filetypes=[("PostScript", "*.ps"), ("All files", "*.*")])
    if file:
        canvas.postscript(file=file, colormode="color")
        messagebox.showinfo("Saved", f"Drawing saved as {file}")

# Window
root = tk.Tk()
root.title("Improved Drawing App")
root.geometry("750x600")

current_color = "black"
pen_size = 3
eraser_mode = False
last_x = last_y = None

canvas = tk.Canvas(root, bg="white", width=730, height=450)
canvas.pack(pady=10)

canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", end_draw)

# Controls
controls = tk.Frame(root)
controls.pack(pady=5)

# Colors
colors = ["black", "red", "blue", "green", "yellow", "purple", "orange", "pink", "brown", "gray"]
for color in colors:
    btn = tk.Button(controls, bg=color, width=2, height=1,
                    command=lambda c=color: change_color(c))
    btn.pack(side=tk.LEFT, padx=2)

# Tools
tools = tk.Frame(root)
tools.pack(pady=5)

tk.Button(tools, text="Eraser", command=toggle_eraser).pack(side=tk.LEFT, padx=5)
tk.Button(tools, text="Undo", command=undo).pack(side=tk.LEFT, padx=5)
tk.Button(tools, text="Clear", command=clear_canvas).pack(side=tk.LEFT, padx=5)
tk.Button(tools, text="Save", command=save_drawing).pack(side=tk.LEFT, padx=5)

# Sizes
size_frame = tk.Frame(root)
size_frame.pack(pady=5)
tk.Label(size_frame, text="Pen size:").pack(side=tk.LEFT)
for size in [2, 4, 8, 12, 20]:
    tk.Button(size_frame, text=str(size), width=3,
              command=lambda s=size: change_size(s)).pack(side=tk.LEFT, padx=2)

root.mainloop()