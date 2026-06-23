import tkinter as tk
import math

WIDTH = 800
HEIGHT = 700

root = tk.Tk()
root.title("I Love You Heart")
root.configure(bg="black")

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="black",
    highlightthickness=0
)
canvas.pack()

# Membuat titik heart
points = []

for t in range(360):

    rad = math.radians(t)

    x = 16 * (math.sin(rad) ** 3)
    y = (
        13 * math.cos(rad)
        - 5 * math.cos(2 * rad)
        - 2 * math.cos(3 * rad)
        - math.cos(4 * rad)
    )

    scale = 18

    x *= scale
    y *= scale

    points.append((WIDTH // 2 + x, HEIGHT // 2 - y))

offset = 0

def animate():
    global offset

    canvas.delete("all")

    # Lebih rapat
    for i in range(0, len(points), 2):

        idx = (i + offset) % len(points)

        x, y = points[idx]

        # Bagian terlihat lebih panjang
        if (i // 2) % 12 < 10:

            canvas.create_text(
                x,
                y,
                text="I love you",
                fill="#ff3333",
                font=("Arial", 10, "bold")
            )

    # Lebih lambat
    offset += 1

    root.after(80, animate)

animate()

root.mainloop()