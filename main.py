import tkinter as win
import sys
from tkinter import filedialog

#Selects the bitmap image
if len(sys.argv) > 1:
    filename = sys.argv[1]
else:
    root = win.Tk()
    root.withdraw()
    filename = filedialog.askopenfilename(filetypes=[("BMP files", "*.bmp")])
    root.destroy()
    if not filename:
        filename = input("Put the image into the same folder and enter the full name: ")

if not filename:
    print("No file selected.")
    sys.exit(1)

#Open the image and read its data(am sexy btw)
with open(filename, "rb") as file:
    header = file.read(54)

    if header[:2] != b'BM' and int.from_bytes(header[28:30], 'little') != 24:
        print("Only 24-bit uncompressed BMP files are supported.")
        sys.exit(1)

    xmax = int.from_bytes(header[18:22], 'little')  # width
    ymax = int.from_bytes(header[22:26], 'little')  # height
    pixelstart = int.from_bytes(header[10:14], 'little')

    bytes_per_pixel = 3
    row_size_without_padding = xmax * bytes_per_pixel
    padding_per_row = (4 - (row_size_without_padding % 4)) % 4  

    #Load pixels (I told u am sexy)
    pixels = [[(0, 0, 0) for _ in range(xmax)] for _ in range(ymax)]
    file.seek(pixelstart)

    for row in range(ymax):
        file_row = ymax - 1 - row  # BMP is bottom-up
        for col in range(xmax):
            B = file.read(1)[0]
            G = file.read(1)[0]
            R = file.read(1)[0]
            pixels[file_row][col] = (R, G, B)
        file.seek(padding_per_row, 1)  # skip padding

#Create tkinter window and put the image in it (Finnalyyyyyy bruhhhhhhh)
root = win.Tk()
root.title(filename)

img = win.PhotoImage(width=xmax, height=ymax)
for y in range(ymax):
    row_colors = " ".join(f"#{R:02x}{G:02x}{B:02x}" for (R, G, B) in pixels[y])
    img.put(f"{{{row_colors}}}", (0, y))

canvas = win.Canvas(root, width=xmax, height=ymax, highlightthickness=0)
canvas.pack()
canvas.create_image(0, 0, anchor=win.NW, image=img)
canvas.image = img  #Because python has a fucking garbage collector I spend a fucking 30 min on this

root.mainloop()


