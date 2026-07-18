import random
from collections import defaultdict


class Maze:
    def __init__(self,master,area, height,width):
        self.window = master
        self.height,self.width = height, width
        self.area = area
        self.__passages = defaultdict(set)
        self.__visited = set()
        self.matri = ((self.height // self.area),(self.width // self.area))
        self.last = ((area - 1), (area - 1))
        self.line_list = defaultdict(dict)

        self.dfs(0,0)

        self.finish_canves = self.last[0] * self.matri[0], self.last[1] * self.matri[1]
        self.finish = master.create_rectangle(self.finish_canves[0] + 10,self.finish_canves[1] + 10,self.width - 10,self.height - 10,fill="green")

        self.center()

        # ToDo: task 1.
        # створити функцію, яка буде рахувати відстань між об'єктами (гравець та фініш).

        # ToDo: task 2.
        # перевіряти відстань між гравцем (людина або ШІ) та фінішем для того, щоб зупиняти гру.



    def center(self):
        x = self.finish_canves[0] + (self.width - self.finish_canves[0]) // 2
        y = self.finish_canves[1] + (self.height - self.finish_canves[1]) // 2
        return x, y



    def neighbors(self,r,c):
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.area and 0 <= nc < self.area:
                yield nr, nc

    def dfs(self, r, c):
        stack = [(r, c)]
        self.__visited.add((r, c))
        while stack:
            r, c = stack[-1]
            dirs = list(self.neighbors(r, c))
            random.shuffle(dirs)
            advanced = False
            for nr, nc in dirs:
                if (nr, nc) not in self.__visited:
                    self.__passages[(r, c)].add((nr, nc))
                    self.__passages[(nr, nc)].add((r, c))
                    self.__visited.add((nr, nc))
                    stack.append((nr, nc))
                    advanced = True
                    break
            if not advanced:
                stack.pop()

    def display_maze(self):
        h = 0
        for i in range(self.area):
            w = 0
            for j in range(self.area):
                if j < self.area - 1 and (i, j + 1) not in self.__passages[(i, j)]:
                    right_id = self.window.create_line(
                        w + self.matri[1], h,
                        w + self.matri[1], h + self.matri[0],
                        width=2, fill="black"
                    )
                    self.line_list[(i, j)]['right'] = right_id

                if i < self.area - 1 and (i + 1, j) not in self.__passages[(i, j)]:
                    bottom_id = self.window.create_line(
                        w, h + self.matri[0],
                           w + self.matri[1], h + self.matri[0],
                        width=2, fill="black"
                    )
                    self.line_list[(i, j)]['bottom'] = bottom_id

                w += self.matri[1]
            h += self.matri[0]

        # outer border
        total_w = self.area * self.matri[1]
        total_h = self.area * self.matri[0]
        self.window.create_rectangle(0, 0, total_w, total_h, width=2, outline="black")

    def ret_marti(self):
        return self.matri

    def ret_passages(self):
        return self.__passages
