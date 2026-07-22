import tkinter as tk

from canves import Canvas


class Window(tk.Tk):
    def __init__(self):
        tk.Tk.__init__(self)
        self.WIDTH = 500
        self.HEIGHT = 500
        self.geometry(f'{self.WIDTH}x{self.HEIGHT}')
        self.title("maze")
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        self.area = 10
        self.player_speed = 1
        self.bot_speed = 1
        self.pages = {}

        self.page1 = Page1(self, self.pages, self.HEIGHT, self.WIDTH)
        self.page1.grid(row=0, column=0, sticky="nsew")
        self.pages["Page1"] = self.page1
        self.page1.tkraise()


class Page1(tk.Frame):
    def __init__(self, master,pages,HEIGHT,WIDTH):
        tk.Frame.__init__(self, master)
        self.pages = pages
        self.master = master
        self.HEIGHT = HEIGHT
        self.WIDTH = WIDTH
        self.title = "Menu"
        self.configure(background="gray16")
        for i in range(9):
            self.rowconfigure(i, weight=1)
            self.columnconfigure(i, weight=1)
        self.buttom = tk.Button(
            self,
        text = "Start",
        background = "gray16",
        foreground = "white smoke",
        activebackground = "gray12",
        activeforeground = "white",
        relief = "ridge",
        font = ("Arial", 12),
        bd = 1,
        command = self.next_page
        )
        self.buttom_setting = tk.Button(
            self,
            text="Settings",
            background="gray16",
            foreground="white smoke",
            activebackground="gray12",
            activeforeground="white",
            relief="ridge",
            font=("Arial", 12),
            bd=1,
            command=self.page_settings
        )
        self.buttom_setting.grid(row=3, column=4, sticky="new")

        self.buttom.grid(row=2, column=4, sticky="new")
    def next_page(self):
        self.page2 = Page2(self.master,self.HEIGHT,self.WIDTH,self.master.area)
        self.page2.grid(row=0, column=0, sticky="nsew")
        self.pages["Page2"] = self.page2
        self.page2.tkraise()

    def page_settings(self):
        self.page_setting = Page_setting(self.master)
        self.page_setting.grid(row=0, column=0, sticky="nsew")
        self.pages["page_setting"] = self.page_setting
        self.page_setting.tkraise()

class Page2(tk.Frame):
    def __init__(self, master,HEIGHT,WIDTH,area = 10):
        tk.Frame.__init__(self, master)
        self.HEIGHT = HEIGHT
        self.WIDTH = WIDTH
        self.configure(background="gray16")
        self.area = area

        self.canves = Canvas(self,self.HEIGHT,self.WIDTH,self.area,self.master.bot_speed,self.master.player_speed)
        self.canves.grid(row=0, column=0, sticky="nsew")
        self.check_win()


    def check_win(self):
        if self.canves.winer == "P":
            self.show_win_screen()
        elif self.canves.winer == "B":
            self.show_lose_screen()
        else:
            self.after(150, self.check_win)

    def show_win_screen(self):
        self.label = tk.Label(self,text="Вітаємо! Ви пройшли лабіринт. Перемога",font=("Arial", 18),bd=1,relief="solid",background="gray16",fg="white")
        self.label.grid(row=1, column=0, sticky="n")
        for i in range(3):
            self.rowconfigure(i, weight=1)
        self.columnconfigure(0, weight=1)


        self.button_next = tk.Button(
                            self,
                            text="Back",
                            font=("Arial", 18),
                            bd=1,
                            relief="solid",
                            background="gray16",
                            fg="white",
                            activebackground="gray12",
                            activeforeground="white",
                            command=lambda : self.destroy()
                        )
        self.button_next.grid(row=2, column=0, sticky="se")
    def show_lose_screen(self):
        self.label = tk.Label(self,text="Нажаль ви програли!",font=("Arial", 18),bd=1,relief="solid",background="gray16",fg="white")
        self.label.grid(row=1, column=0, sticky="n")
        for i in range(3):
            self.rowconfigure(i, weight=1)
        self.columnconfigure(0, weight=1)


        self.button_next = tk.Button(
                            self,
                            text="Back",
                            font=("Arial", 18),
                            bd=1,
                            relief="solid",
                            background="gray16",
                            fg="white",
                            activebackground="gray12",
                            activeforeground="white",
                            command=lambda : self.destroy()
        )
        self.button_next.grid(row=2, column=0, sticky="se")

class Page_setting(tk.Frame):
    def __init__(self, master):
        tk.Frame.__init__(self, master)
        self.master = master
        self.configure(background="gray16")
        for i in range(10):
            self.rowconfigure(i, weight=1)
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1,weight=1)



        self.slader = tk.Scale(self,from_=5,to=20,orient=tk.HORIZONTAL,background="gray16",foreground="white",bd=0,highlightthickness=0,relief="flat")
        self.slader.grid(row=4, column=1, sticky="ews")

        self.slader_speed_pl = tk.Scale(self,from_=0,to=5,orient=tk.HORIZONTAL,background="gray16",foreground="white",bd=0,highlightthickness=0,relief="flat")
        self.slader_speed_pl.grid(row=3, column=1, sticky="ews")

        self.slader_speed_bot = tk.Scale(self,from_=0,to=5,orient=tk.HORIZONTAL,background="gray16",foreground="white",bd=0,highlightthickness=0,relief="flat")
        self.slader_speed_bot.grid(row=2, column=1, sticky="ews")

        self.text = tk.Label(self,background="gray16",foreground="white",text="Ширина лабіринту:",font=("Arial", 12))
        self.text.grid(row=4, column=0, sticky="se")
        self.text = tk.Label(self,background="gray16",foreground="white",text="Швиткість:",font=("Arial", 12))
        self.text.grid(row=3, column=0, sticky="se")
        self.text = tk.Label(self,background="gray16",foreground="white",text="Швиткість бота:",font=("Arial", 12))
        self.text.grid(row=2, column=0, sticky="se")

        self.buttom_exit = tk.Button(
            self,
            text="Exit"
            ,fg="white"
            ,relief="solid"
            ,command= self.destroy,
            font=("Arial", 12)
            ,bd=0,highlightthickness=0,background="gray",activebackground="gray12",activeforeground="white",width=15,height=2)
        self.buttom_exit.grid(row=10, column=1, sticky="es")

    def save_exit_setting(self):
        self.master.area = self.slader.get()
        self.master.player_speed = self.slader_speed_pl.get()
        self.master.bot_speed = self.slader_speed_bot.get()
        self.destroy()



window = Window()
window.mainloop()

