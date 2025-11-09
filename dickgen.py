def circle(diameter, number):
    radius = diameter/2
    for y in range(diameter):
        line = ""
        for x in range(diameter):
            outline = ((x - radius + 0.5) ** 2 + (y - radius + 0.5) ** 2)** 0.5
            if radius + 0.5 >= outline >= radius - 0.5:
                line += " *"
            else: 
                line += "  "
        print(line * number)

size = int(input("Enter your size: "))
if size < 6: raise SystemExit("Too Small")
circsize = int((3 * size) / 4)
slopesec = int((size /4) + 1)
line = ""
print(" " * size + "-" * size)
for i in range(slopesec):
    print(" " * (size - i - 1) + "/" + " " * int((size + 2 * i) / 2) + "|" + " " * (int((size + 2 * i) / 2) - (size + 1) % 2) + "\\")
print(" " * (size - slopesec - 1) + "|" + "-" * (size + 2 * slopesec) + "|")
for i in range(size - 1):
    print(" " * (size - slopesec - 1) + "|" + " " * (size + 2 * slopesec) + "|")
circle(circsize, 2)