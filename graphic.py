from tkinter import Tk, BOTH, Canvas 
class Window:
    def __init__(self, width ,hight):
        self.root = Tk()
        self.root.title("My Window")
        self.root.geometry(f"{width}x{hight}")
        self.canvas = Canvas(self.root, bg="white")
        self.canvas.pack(fill=BOTH, expand=True)
        self.isRunning = False
        self.root.protocol("WM_DELETE_WINDOW", self.close) 
    
    def draw_line(self, line, fill_color="black"):
        line.draw(self.canvas , fill_color)
    def redraw (self): 
          self.root.update_idletasks()
          self.root.update()
    def wait_for_close(self):
        self.isRunning = True
        while self.isRunning:
            self.redraw()
 
    def close(self):
        self.isRunning = False

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
class Line:
    def __init__(self, p1, p2): 
     self.p1 = p1
     self.p2 = p2

    def draw(self, canvas, fill_color="black"):
        canvas.create_line(
            self.p1.x, self.p1.y, self.p2.x, self.p2.y, fill=fill_color, width=2
        )