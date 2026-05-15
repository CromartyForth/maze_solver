from tkinter import Tk, BOTH, Canvas
import time
import random

class Window:

    windowRunning = False

    def __init__(self, width, height):
        self.width = width
        self.height = height


        self.__root = Tk()
        self.__root.title()

        self.canvas = Canvas(self.__root, width=self.width, height=self.height)
        self.canvas.pack()

        self.__root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self):
        self.__root.update_idletasks()
        self.__root.update()

    def wait_for_close(self):
        self.windowRunning = True
        while self.windowRunning == True:
            self.redraw()
    
    def close(self):
        self.windowRunning = False

    def draw_line(self, line, fill_colour):
        line.draw(self.canvas, fill_colour)


class Point:
    def __init__(self, x, y):
        self.X = x
        self.Y = y

class Line:
    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2
    
    def draw(self, canvas, fill_colour):
        canvas.create_line(self.point1.X, self.point1.Y, self.point2.X, self.point2.Y, fill=fill_colour, width=2)

class Cell:
    def __init__(self, win):
        self.__win = win
        
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True

        # two points define the size of a square cell
        # other points can be calculated on the fly
        self.__x1 = -1
        self.__y1 = -1
        self.__x2 = -1
        self.__y2 = -1

        self.visited = False
    
    
    def draw(self, x1, y1, x2, y2):
        # set members
        self.__x1 = x1
        self.__x2 = x2
        self.__y1 = y1
        self.__y2 = y2

        if self.__win is None:
            return
        
        fill = "#d9d9d9"
        if self.has_top_wall == True:
            fill = "green"
        pt1 = Point(self.__x1, self.__y1)
        pt2 = Point(self.__x2, self.__y1)
        line = Line(pt1, pt2)
        self.__win.draw_line(line, fill)

        fill = "#d9d9d9"
        if self.has_right_wall == True:
            fill = "red"
        pt1 = Point(self.__x2, self.__y1)
        pt2 = Point(self.__x2, self.__y2)
        line = Line(pt1, pt2)
        self.__win.draw_line(line, fill)
        
        fill = "#d9d9d9"
        if self.has_bottom_wall == True:
            fill = "blue"
        pt1 = Point(self.__x2, self.__y2)
        pt2 = Point(self.__x1, self.__y2)
        line = Line(pt1, pt2)
        self.__win.draw_line(line, fill)

        fill = "#d9d9d9"
        if self.has_left_wall == True:
            fill = "orange"
        pt1 = Point(self.__x1, self.__y2)
        pt2 = Point(self.__x1, self.__y1)
        line = Line(pt1, pt2)
        self.__win.draw_line(line, fill)

    

    def draw_move(self, to_cell, undo=False):
        if self.__win is None:
            return
        fill = "hot pink" if undo == True else "grey"

        centerX = ((self.__x2 - self.__x1) / 2 ) + self.__x1
        centerY = ((self.__y2 - self.__y1) / 2 ) + self.__y1
        self_center = Point(centerX , centerY)

        centerX = ((to_cell.__x2 - to_cell.__x1) / 2) + to_cell.__x1
        centerY = ((to_cell.__y2 - to_cell.__y1) / 2) + to_cell.__y1
        to_cell_center = Point(centerX , centerY)

        line = Line(self_center, to_cell_center)
        self.__win.draw_line(line, fill)


class Maze:
    def __init__(
        self,
        x1,
        y1,
        num_rows,
        num_cols,
        cell_size_x,
        cell_size_y,
        win=None,
        seed=None
    ):
        self.x1 = x1
        self.y1 = y1
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.__win = win
        self.__seed = seed
        
        if self.__seed != None:
            random.seed(seed)
        self.__cells = []
        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()
    
    def __create_cells(self):
        for i in range(self.num_cols):
            col = []
            for j in range(self.num_rows):
                col.append(Cell(self.__win))
            self.__cells.append(col)
        
        for i in range(self.num_cols):
            for j in range(self.num_rows):
                self.__draw_cell(i, j)
        

    def __draw_cell(self, i ,j):
        pt1x = (i * self.cell_size_x) + self.x1
        pt2x = ((i + 1) * self.cell_size_x) + self.x1
        pt1y = (j * self.cell_size_y) + self.y1
        pt2y = ((j + 1) * self.cell_size_y) + self.y1

        self.__cells[i][j].draw(pt1x, pt1y, pt2x, pt2y)
        self.__animate()

    def __animate(self):
        if self.__win is None:
            return
        self.__win.redraw()
        time.sleep(0.01)
    
    def __break_entrance_and_exit(self):
        # remove top left wall
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)

        # remove bottom right wall
        self.__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall = False
        self.__draw_cell(self.num_cols - 1, self.num_rows - 1)

    def __break_walls_r(self, i, j):  
        while True:

            # list to hold the visitable cells
            visitable_cells = []

            # mark current cell visited
            self.__cells[i][j].visited = True
            
            # add adjacent cells to visit list if .visited == False
            # check up
            if j - 1 > -1:
                # print(f"{i}:{j-1} {self.__cells[i][(j - 1)].visited}")
                if self.__cells[i][(j - 1)].visited == False:
                    visitable_cells.append((i, j - 1, "up")) # tuple
            # check right
            if i + 1 < self.num_cols:
                # print(f"{i + 1}:{j} {self.__cells[i + 1][j].visited}") # changed
                if self.__cells[i + 1][j].visited == False:
                    visitable_cells.append((i + 1, j, "right"))
            # check down
            if j + 1 < self.num_rows:
                # print(f"{i}:{j + 1} {self.__cells[i][(j + 1)].visited}")
                if self.__cells[i][(j + 1)].visited == False:
                    visitable_cells.append((i, j + 1, "down"))
            # check left
            if i - 1 > -1:
                # print(f"{i-1}:{j} {self.__cells[(i - 1)][j].visited}")
                if self.__cells[(i - 1)][j].visited == False:
                    visitable_cells.append((i - 1, j, "left"))

            # print(f"{i}:{j}  {visitable_cells}")
            # are there any directions to go? Return if not.
            if len(visitable_cells) == 0:
                # render current cell
                # print("draw cell")
                # print(f"top wall: {self.__cells[i][j].has_top_wall}")
                # print(f"bottom wall: {self.__cells[i][j].has_bottom_wall}")
                self.__draw_cell(i, j)
                return

            # pick random direction
            new_direction = random.choice(visitable_cells)
            k = new_direction[0]
            l = new_direction[1]
            new_cell = self.__cells[k][l]
            
            # break walls to new cell.
            # print(f"new direction: {new_direction[2]}")
            if new_direction[2] == "up":
                self.__cells[i][j].has_top_wall = False
                self.__cells[k][l].has_bottom_wall = False
            
            elif new_direction[2] == "right":
                self.__cells[i][j].has_right_wall = False
                self.__cells[k][l].has_left_wall = False

            elif new_direction[2] == "down":
                self.__cells[i][j].has_bottom_wall = False
                self.__cells[k][l].has_top_wall = False
            
            elif new_direction[2] == "left":
                self.__cells[i][j].has_left_wall = False
                self.__cells[k][l].has_right_wall = False
            
            # move to new cell by calling __break_walls_r
            self.__break_walls_r(new_direction[0], new_direction[1])
        

    def __reset_cells_visited(self):
        for i in range(self.num_cols):
            for j in range(self.num_rows):
                self.__cells[i][j].visited = False


    def solve(self):
        return self._solve_r(0, 0)
        
    def _solve_r(self, i, j):
        
        #animate the solution
        self.__animate()

        # mark current cell as visited
        self.__cells[i][j].visited = True

        # are you at the finish
        if self.__cells[i][j] == self.__cells[self.num_cols - 1][self.num_rows -1]:
            return True
        
        # follow path.
        # check right wall
        if self.__cells[i][j].has_right_wall == False and self.__cells[i + 1][j].visited == False:
            # move to this cell
            self.__cells[i][j].draw_move(self.__cells[i + 1][j], undo=False)
            # call _solve_r on new cell position
            if self._solve_r(i + 1, j):
                return True
            # undo draw move
            self.__cells[i][j].draw_move(self.__cells[i + 1][j], undo=True)

        # check bottom wall
        if self.__cells[i][j].has_bottom_wall == False and self.__cells[i][(j + 1)].visited == False:
            # draw move to this cell
            self.__cells[i][j].draw_move(self.__cells[i][(j + 1)], undo=False)
            # call _solve_r on new cell position
            if self._solve_r(i, j + 1):
                return True
            # undo draw move
            self.__cells[i][j].draw_move(self.__cells[i][(j + 1)], undo=True)
            
        # check left wall
        if self.__cells[i][j].has_left_wall == False and self.__cells[(i - 1)][j].visited == False:
            # move to this cell
            self.__cells[i][j].draw_move(self.__cells[(i - 1)][j], undo=False)
            # call _solve_r on new cell position
            if self._solve_r(i - 1, j):
                return True
            # undo draw move
            self.__cells[i][j].draw_move(self.__cells[(i - 1)][j], undo=True)
        
        # check top wall
        if self.__cells[i][j].has_top_wall == False and self.__cells[i][(j - 1)].visited == False:
            # move to this cell
            self.__cells[i][j].draw_move(self.__cells[i][(j - 1)], undo=False)
            # call _solve_r on new cell position
            if self._solve_r(i, j - 1):
                return True
            # undo draw move
            self.__cells[i][j].draw_move(self.__cells[i][(j - 1)], undo=True)

        # dead end
        return False

def main():
    win = Window(1200, 800)
    
    myMaze = Maze(20, 20, 35, 55, 15, 15, win)
    myMaze.solve()
    
    win.wait_for_close()

if __name__ == "__main__":
    main()