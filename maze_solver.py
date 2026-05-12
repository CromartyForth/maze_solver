from tkinter import Tk, BOTH, Canvas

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

class cell:
    def __init__(self, window):
        self.__win = window
        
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
       
        # draw top wall
        if self.has_top_wall == True:
            print("has top")
            pt1 = Point(self.__x1, self.__y1)
            print(pt1.X, pt1.Y)
            pt2 = Point(self.__x2, self.__y1)
            line = Line(pt1, pt2)
            self.__win.draw_line(line, "green")
            print("look a new line?")

        if self.has_right_wall == True:
            print("has top")
            pt1 = Point(self.__x2, self.__y1)
            print(pt1.X, pt1.Y)
            pt2 = Point(self.__x2, self.__y2)
            line = Line(pt1, pt2)
            self.__win.draw_line(line, "red")
            print("look a new line?")
        
        if self.has_bottom_wall == True:
            print("has top")
            pt1 = Point(self.__x2, self.__y2)
            print(pt1.X, pt1.Y)
            pt2 = Point(self.__x1, self.__y2)
            line = Line(pt1, pt2)
            self.__win.draw_line(line, "blue")
            print("look a new line?")

        if self.has_left_wall == True:
            print("has top")
            pt1 = Point(self.__x1, self.__y2)
            print(pt1.X, pt1.Y)
            pt2 = Point(self.__x1, self.__y1)
            line = Line(pt1, pt2)
            self.__win.draw_line(line, "orange")
            print("look a new line?")
    

    def draw_move(self, to_cell, undo=False):
        fill = "red" if undo == True else "grey"

        centerX = ((self.__x2 - self.__x1) / 2 ) + self.__x1
        centerY = ((self.__y2 - self.__y1) / 2 ) + self.__y1
        self_center = Point(centerX , centerY)

        centerX = ((to_cell.__x2 - to_cell.__x1) / 2) + to_cell.__x1
        centerY = ((to_cell.__y2 - to_cell.__y1) / 2) + to_cell.__y1
        to_cell_center = Point(centerX , centerY)

        line = Line(self_center, to_cell_center)
        self.__win.draw_line(line, fill)


def main():
    win = Window(800, 600)
    
    cell1 = cell(win)
    cell1.draw(10,10,40,40)

    cell2 = cell(win)
    cell2.draw(50,10,80,40)

    cell3 = cell(win)
    cell3.draw(10,50,40,80)
    
    cell1.draw_move(cell2)
    cell2.draw_move(cell3)

    win.wait_for_close()


main()