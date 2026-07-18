from math import sqrt
from time import sleep


class Unit:
    def __init__(self, master, marti, speed, height, width,passages,maze_finish):
        self.finish_canvas = maze_finish
        self.master = master # вікно для виведення персонажа
        self.marti = marti
        self.passages = passages
        self.height = height
        self.width = width
        # поточні кординаити/ кординати спавну
        self.x = 0
        self.y = 0
        self.speed = speed
        self.color = "blue"
        self.weight = 20
        self.plas = None # обєкт
        self.keys = set()


    def create_unit(self):
        self.plas = self.master.create_oval(self.x, self.y, self.x + self.weight, self.y + self.weight, fill=self.color)

    def key_down(self,event):
        self.keys.add(event.keysym)

    def key_up(self,event):
        self.keys.discard(event.keysym)

    def sell_block(self,x,y):
        c = x // self.marti[0]
        r = y // self.marti[1]
        return r,c

    def flast(self,cell_A,cell_B):
        if cell_A == cell_B:
            return True
        elif cell_B in self.passages[cell_A]:
            return True
        else:
            return False
    # рух
    def update(self):
        dx = 0
        dy = 0
        p_x, p_y = self.center()
        f_x, f_y = self.finish_canvas
        if sqrt((f_x - p_x) ** 2 + (f_y - p_y) ** 2)  > 15:

            if "w" in self.keys and self.y > 0:
                next_block = self.y - self.speed
                block = self.sell_block(self.x,self.y)
                right_block = self.sell_block(self.x + self.weight, self.y)
                next_cell = self.sell_block(self.x,next_block)
                if self.flast(block,next_cell) and self.flast(right_block,next_cell):
                    self.y -= self.speed
                    dy -= self.speed

            if "s" in self.keys and (self.y + self.weight) < self.height:
                next_block = (self.y + self.weight) + self.speed
                block = self.sell_block(self.x, self.y)
                right_block = self.sell_block(self.x + self.weight, self.y + self.weight)
                next_cell = self.sell_block(self.x, next_block)
                if self.flast(block, next_cell) and self.flast(right_block, next_cell):
                    self.y += self.speed
                    dy += self.speed

            if "a" in self.keys and self.x > 0:
                next_block = self.x - self.speed
                block = self.sell_block(self.x, self.y)
                bottom_block = self.sell_block(self.x, self.y + self.weight)
                next_cell = self.sell_block(next_block, self.y)
                if self.flast(block, next_cell) and self.flast(bottom_block, next_cell):
                    self.x -= self.speed
                    dx -= self.speed

            if "d" in self.keys and (self.x + self.weight) < self.width:
                next_block = (self.x + self.weight) + self.speed
                block = self.sell_block(self.x, self.y)
                bottom_block = self.sell_block(self.x + self.weight, self.y + self.weight)
                next_cell = self.sell_block(next_block, self.y)
                if self.flast(block, next_cell) and self.flast(bottom_block, next_cell):
                    self.x += self.speed
                    dx += self.speed


            self.move(self.plas, dx, dy)

            self.master.after(16, self.update)
        else:
            sleep(1)
            self.master.game_win()
            self.master.destroy()

    def move(self, obj, dx, dy):
        self.master.move(obj, dx, dy)

    def center(self):
        x = self.x + (self.weight // 2)
        y = self.y + (self.weight // 2)
        return x, y




