from cords import Cell
import time 

class Maze : 
    def __init__(self,x1,y1,num_rows,num_cols,cell_size_x,cell_size_y, win):
        self.x1 = x1
        self.y1 = y1
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.win = win
        self.cells = [] 
        self.create_celles()
        self.break_entrance_and_exit()
        self.reset_visited()
    def create_celles(self):
        for i in range(self.num_rows):
            col_cells = []
            for j in range(self.num_cols):
                cell = Cell(self.win)
                col_cells.append(cell)
            self.cells.append(col_cells)
        for i in range(self.num_rows):
            for j in range(self.num_cols):
              self.draw_cell(i, j)
    def draw_cell(self, i , j):
        if self.win is None:
            return
        x1 = self.x1 + j * self.cell_size_x
        y1 = self.y1 + i * self.cell_size_y
        x2 = x1 + self.cell_size_x
        y2 = y1 + self.cell_size_y
        self.cells[i][j].draw(x1, y1, x2, y2)
        self.animate_cell(t=0.01)
    def animate_cell(self ,t :int):
        if self.win is None:
            return
        self.win.redraw()
        time.sleep(t)

    def break_entrance_and_exit(self): 
        #Self.walls = [True, True, True, True]  # top, right, bottom, left
        self.cells[0][0].walls[0]= False  # Open left wall of entrance cell 
        self.cells[self.num_rows - 1][self.num_cols - 1].walls[2]= False # Open right wall of exit cell
        self.draw_cell(0,0)
        self.draw_cell(self.num_rows - 1, self.num_cols - 1)
    def reset_visited(self):
        for i in range(self.num_rows):
            for j in range(self.num_cols):
                self.cells[i][j].visited = False
    def dfs(self , start_row , start_col , end_row , end_col):
        stack = []
        stack.append((start_row, start_col))
        self.cells[start_row][start_col].visited = True
        while stack:
            current_row, current_col = stack.pop()  
            current_cell = self.cells[current_row][current_col]
            if (current_row, current_col) == (end_row, end_col):
                print("Reached the exit!")
                return True
            neighbors = self.get_unvisited_neighbors(current_row, current_col)
            if neighbors:
                stack.append((current_row, current_col))  # Push current cell back to stack
                next_row, next_col = neighbors[0]  # Choose one neighbor to visit
                next_cell = self.cells[next_row][next_col]
                self.remove_walls(current_cell, next_cell, current_row, current_col, next_row, next_col)
                next_cell.visited = True
                current_cell.draw_move(next_cell)
                self.draw_cell(current_row, current_col)
                self.draw_cell(next_row, next_col)
                stack.append((next_row, next_col))  # Push the chosen neighbor to stack
            else:
                if stack:
                    prev_row, prev_col = stack[-1]
                    prev_cell = self.cells[prev_row][prev_col]
                    current_cell.draw_move(prev_cell, undo=True)
                    self.draw_cell(current_row, current_col)
                    self.draw_cell(prev_row, prev_col)
        print("No path found!")
        return False
    def get_unvisited_neighbors(self, row, col):
            neighbors = []
            directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # Up, Right, Down, Left
            for dr, dc in directions:
                r, c = row + dr, col + dc
                if 0 <= r < self.num_rows and 0 <= c < self.num_cols and not self.cells[r][c].visited:
                    neighbors.append((r, c))
            return neighbors
    def remove_walls(self, current_cell, next_cell, current_row, current_col, next_row, next_col):
            if current_row == next_row:  # Same row
                if current_col < next_col:  # Next cell is to the right
                    current_cell.walls[1] = False  # Remove right wall of current cell
                    next_cell.walls[3] = False  # Remove left wall of next cell
                else:  # Next cell is to the left
                    current_cell.walls[3] = False  # Remove left wall of current cell
                    next_cell.walls[1] = False  # Remove right wall of next cell
            elif current_col == next_col:  # Same column
                if current_row < next_row:  # Next cell is below
                    current_cell.walls[2] = False  # Remove bottom wall of current cell
                    next_cell.walls[0] = False  # Remove top wall of next cell
                else:  # Next cell is above
                    current_cell.walls[0] = False  # Remove top wall of current cell
                    next_cell.walls[2] = False  # Remove bottom wall of next cell   
            self.draw_cell(current_row, current_col)
            self.draw_cell(next_row, next_col)  
            self.animate_cell(t=0.01)
          