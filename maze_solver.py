from tkinter import Tk, BOTH, Canvas

class Window:

    windowRunning = False

    def __init__(self, width, height, title):
        self.width = width
        self.height = height


        self.__root = Tk()
        self.__root.title(title)

        self.canvas = Canvas(self.__root)
        self.canvas.pack()

        self.__root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self):
        self.__root.update_idletasks()
        self.__root.update()

    def waitForClose(self):
        self.windowRunning = True
        while self.windowRunning == True:
            self.redraw()
    
    def close(self):
        self.windowRunning = False


def main():
    win = Window(800, 600)
    win.wait_for_close()
