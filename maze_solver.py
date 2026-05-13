from tkinter import Tk, BOTH, Canvas
import time

class Window:

    windowRunning = False

    def __init__(self, width, height):
        self.width = width
        self.height = height


        self.__root = Tk()
        self.__root.title()

        self.canvas = Canvas(self.__root)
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
    ):
        self.x1 = x1
        self.y1 = y1
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.__win = win

        self.__cells = [[0] * self.num_rows] * self.num_cols
        self.__create_cells()
        self.__break_entrance_and_exit()
    
    def __create_cells(self):
        for i in range(self.num_cols):
            for j in range(self.num_rows):
                self.__cells[i][j] = Cell(self.__win)

        for i in range(self.num_cols):
            for j in range(self.num_rows):
                self.__draw_cell(i,j)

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
        time.sleep(0.03)
    
    def __break_entrance_and_exit(self):
        # remove top left wall
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)

        # remove bottom right wall
        self.__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall = False
        self.__draw_cell(self.num_cols - 1, self.num_rows - 1)


def main():
    win = Window(800, 600)
    
    myMaze = Maze(20, 20, 12, 16, 20, 20, win)
    
    win.wait_for_close()

if __name__ == "__main__":
    main()