import tkinter as tk

from bot import Bot
from create_maze import Maze
from unit import Unit


class Canvas(tk.Canvas):
    def __init__(self, master, height, width,area):
        super().__init__(
            master,
            width=width,
            height=height,

        )
        self.area = area
        self.winer = None
        self.height = height
        self.width = width

        self.maze = Maze(self,self.area,self.height,self.width)
        self.maze.display_maze()


        self.player = Unit(self,self.maze.ret_marti(),1, self.height, self.width,self.maze.ret_passages(),self.maze.center())
        self.bot = Bot(self, self.maze.ret_marti(),1, self.height, self.width,self.maze.ret_passages(),self.maze.last,self.maze.center())
        self.bot.create_bot()


        self.player.create_unit()
        self.bind("<KeyPress>", self.player.key_down)
        self.bind("<KeyRelease>", self.player.key_up)


        self.player.update()



        self.bot.update()
        self.focus_set()

    def get_winer(self):
        return self.winer

    def game_win(self):
        self.winer = "P"
    def game_lose(self):
        self.winer = "B"



