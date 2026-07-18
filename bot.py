from math import sqrt

class Bot:
    def __init__(self, master, matri, speed, height, width,passages,last,finish):
        self.finish = finish
        self.master = master # вікно для виведення персонажа
        self.matri = matri
        self.passages = passages
        self.height = height
        self.width = width
        # поточні кординаити/ кординати спавну
        self.x = 15
        self.y = 15
        self.speed = speed
        self.color = "red"
        self.weight = 20
        self.plas = None # обєкт
        self.last = last
        self.neighbors = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        self.path = self.dfs(self.passages,(0,0),self.last,set(),{})
        self.position = self.path[(0,0)]

    # ToDo: Task 3.
    # малювати бота за його позицією.
    # або використовувати self.master.move().

    def create_bot(self):
        self.plas = self.master.create_rectangle(self.x,self.y,self.x + self.weight,self.y + self.weight,fill=self.color)
        # x1, y1, x2, y2



    def dfs(self,graph, node, last, visited, path, ):
        visited.add(node)
        if node == last:
            return path
        for i in graph[node]:
            if i not in visited:
                path[node] = i
                result = self.dfs(graph, i, last, visited, path, )
                if result is not None:
                    return result
        if node in path:
            del path[node]
        visited.remove(node)
        return None

    def sell_block(self,x,y):
        c = x // self.matri[0]
        r = y // self.matri[1]
        return r,c

    def update(self):
        dx = 0
        dy = 0
        p_x, p_y = self.center()
        f_x, f_y = self.finish
        if sqrt((f_x - p_x) ** 2 + (f_y - p_y) ** 2) > 15:
            target_y,target_x = self.position[0] * self.matri[0] + self.matri[0] // 2, self.position[1] * self.matri[1] + self.matri[1] // 2

            if p_x > target_x:
                self.x -= self.speed
                dx -= self.speed
            elif p_x < target_x:
                self.x += self.speed
                dx += self.speed
            elif p_y > target_y:
                self.y -= self.speed
                dy -= self.speed
            elif p_y < target_y:
                self.y += self.speed
                dy += self.speed
            else:
                self.position = self.path[self.position]

            self.move(self.plas, dx, dy)
            self.master.after(10, self.update)
        else:
            self.master.game_lose()
            self.master.destroy()
    def move(self, obj, dx, dy):
        self.master.move(obj, dx, dy)

    def center(self):
        x = self.x + (self.weight // 2)
        y = self.y + (self.weight // 2)
        return x, y
