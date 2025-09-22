from graphic import Line , Point 

class Cell :
   def __init__(self, window): 
     self.x1 =-1
     self.y1 =-1
     self.x2 =-1
     self.y2 =-1
     self.win= window  
     self.walls = [True, True, True, True]  # top, right, bottom, left
     self.visited = True
   def draw(self , x1, y1, x2, y2): 
      self.x1 = x1
      self.x2 = x2
      self.y1 = y1
      self.y2 = y2
      self.color = "black"
      if self.walls[0]:  # top wall
          self.win.draw_line(Line(Point(x1, y1), Point(x2, y1)), self.color)
      else : 
            self.win.draw_line(Line(Point(x1, y1), Point(x2, y1)), "white")
      if self.walls[1]:  # right wall
          self.win.draw_line(Line(Point(x2, y1), Point(x2, y2)), self.color)
      else : 
            self.win.draw_line(Line(Point(x2, y1), Point(x2, y2)), "white")
      if self.walls[2]:  # bottom wall
          self.win.draw_line(Line(Point(x1, y2), Point(x2, y2)), self.color)
      else :
            self.win.draw_line(Line(Point(x1, y2), Point(x2, y2)), "white")
      if self.walls[3]:  # left wall
          self.win.draw_line(Line(Point(x1, y1), Point(x1, y2)), self.color)
      else:
          self.win.draw_line(Line(Point(x1, y1), Point(x1, y2)), "white")
   def draw_move(self, to_cell, undo=False):
    start = Point((self.x1 + self.x2) // 2, (self.y1 + self.y2) // 2)
    end = Point((to_cell.x1 + to_cell.x2) // 2, (to_cell.y1 + to_cell.y2) // 2)
    fill_color = "red"
    if undo:
        fill_color = "gray"
    self.win.draw_line(Line(start, end), fill_color)