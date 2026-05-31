import pyxel


class Animation:
    """Class for all the animations happening in the main menu
    """

    def __init__(self, name: str, coord_x: int, coord_y: int, speed: int):
        """Initializes the animations in the main menu

        Args:
            name (str): name of the animation
            coord_x (int): x-coordinate of the animation
            coord_y (int): y-coordinate of the animation
            speed (int): how much the animation moves
        
        asset => Where the asset can be found in the .pyxres file

        """
        self.name = name
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.speed = speed
        if self.name == "sun":
            self.direction = "down"
        if self.name == "laro":
            self.asset = [2, 0, 208, 24, 24]
        if self.name == "title":
            self.asset = [2, 192, 214, 58, 36]

    def sun_update(self):
        """Moves the sun
        """
        if self.coord_y > 70:
            self.direction = "up"
        if self.coord_y < 45:
            self.direction = "down"

        if self.direction == "up":
            self.coord_y -= self.speed
        else:
            self.coord_y += self.speed

    def laro_update(self):
        """Moves the Laro in the background
        """
        if self.coord_x < -300:
            self.coord_x = 496
        else:
            self.coord_x -= self.speed
        if pyxel.frame_count % 4 == 0:
            if self.asset[1] >= 72:
                self.asset[1] = 0
            else:
                self.asset[1] += 24

    def draw(self):
        """Draws the animations on the screen
        """
        if self.name == "sun":
            pyxel.blt(self.coord_x, self.coord_y, 2, 0, 192, 16, 16, colkey=1, scale=5.5)
        elif self.name == "title":
            pyxel.blt(self.coord_x, self.coord_y, *self.asset, colkey=2, scale=3.5)
        else:
            pyxel.blt(self.coord_x, self.coord_y, *self.asset, colkey=13)


class Button:
    """Class for all the buttons in the main menu
    """

    def __init__(self, btn_type: str, coord_x: int, coord_y: int, asset_info: tuple):
        """Initializes the buttons

        Args:
            btn_type (str): Name of the button
            coord_x (int): x-coordinate
            coord_y (int): y-coordinate
            asset_info (tuple): where the asset can be found in the .pyxres file

        """
        self.type = btn_type
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.asset_info = asset_info
        self.mouse_hovering = False
        self.clicked = False

    def draw(self):
        """Draws the buttons on the screen
        """
        pyxel.blt(self.coord_x, self.coord_y, *(self.asset_info[self.mouse_hovering]), colkey=1, scale=2)


class Window:
    """Class for all the window pop-ups in the main menu
    """

    def __init__(self, type: str, coord_x: int, coord_y: int, speed: int, asset: list):
        """Initializes the window and all its properties and settings

        Args:
            type (str): name of the window
            coord_x (int): x-coordinate
            coord_y (int): y-coordinate
            speed (int): how fast the window moves when popping-up
            asset (list): where the asset of the window can be found

        """
        self.type = type
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.speed = speed
        self.asset = asset
        self.animation_done = False
        self.hiding = False
        if self.type == "play":
            self.button1 = Button("level_1", 51, -175, ([1, 144, 160, 24, 24], [1, 168, 160, 24, 24]))
            self.button2 = Button("level_2", 117, -175, ([1, 144, 184, 24, 24], [1, 168, 184, 24, 24]))
            self.button3 = Button("level_3", 189, -175, ([1, 144, 208, 24, 24], [1, 168, 208, 24, 24]))
            self.button4 = Button("level_4", 261, -175, ([1, 144, 232, 24, 24], [1, 168, 232, 24, 24]))
            self.button5 = Button("level_5", 333, -175, ([1, 192, 160, 24, 24], [1, 216, 160, 24, 24]))
            self.button6 = Button("level_6", 405, -175, ([1, 192, 184, 24, 24], [1, 216, 184, 24, 24]))
            self.button7 = Button("level_7", 51, -100, ([1, 192, 208, 24, 24], [1, 216, 208, 24, 24]))
            self.button8 = Button("level_8", 117, -100, ([1, 192, 232, 24, 24], [1, 216, 232, 24, 24]))
            self.button9 = Button("level_9", 189, -100, ([1, 144, 136, 24, 24], [1, 144, 112, 24, 24]))
            self.button10 = Button("level_10", 261, -100, ([1, 168, 136, 24, 24], [1, 168, 112, 24, 24]))
            self.button11 = Button("level_11", 333, -100, ([1, 192, 136, 24, 24], [1, 192, 112, 24, 24]))
            self.button12 = Button("level_12", 405, -100, ([1, 216, 136, 24, 24], [1, 216, 112, 24, 24]))

    def play_window_update(self):
        """Moves the play window and its buttons
        """
        if not self.hiding:
            if self.coord_y < 0:
                self.coord_y += self.speed
                self.button1.coord_y += self.speed
                self.button2.coord_y += self.speed
                self.button3.coord_y += self.speed
                self.button4.coord_y += self.speed
                self.button5.coord_y += self.speed
                self.button6.coord_y += self.speed
                self.button7.coord_y += self.speed
                self.button8.coord_y += self.speed
                self.button9.coord_y += self.speed
                self.button10.coord_y += self.speed
                self.button11.coord_y += self.speed
                self.button12.coord_y += self.speed
            else:
                self.animation_done = True
        elif self.coord_y > -300:
            self.coord_y -= self.speed
            self.button1.coord_y -= self.speed
            self.button2.coord_y -= self.speed
            self.button3.coord_y -= self.speed
            self.button4.coord_y -= self.speed
            self.button5.coord_y -= self.speed
            self.button6.coord_y -= self.speed
            self.button7.coord_y -= self.speed
            self.button8.coord_y -= self.speed
            self.button9.coord_y -= self.speed
            self.button10.coord_y -= self.speed
            self.button11.coord_y -= self.speed
            self.button12.coord_y -= self.speed
        else:
            self.animation_done = True

    def controls_window_update(self):
        """Moves the controls window
        """
        if not self.hiding:
            if self.coord_y < 0:
                self.coord_y += self.speed
            else:
                self.animation_done = True
        elif self.coord_y > -300:
            self.coord_y -= self.speed
        else:
            self.animation_done = True

    def leaderboard_window_update(self):
        """Moves the leaderboard window
        """
        if not self.hiding:
            if self.coord_y < 0:
                self.coord_y += self.speed
            else:
                self.animation_done = True
        elif self.coord_y > -300:
            self.coord_y -= self.speed
        else:
            self.animation_done = True

    def draw(self):
        """Draws the window when clicked
        """
        pyxel.bltm(self.coord_x, self.coord_y, *self.asset, colkey=1)
        if self.type == "play":
            self.play_draw_buttons()

    def play_draw_buttons(self):
        """Draws the buttons when the play button is specifically clicked
        """
        self.button1.draw()
        self.button2.draw()
        self.button3.draw()
        self.button4.draw()
        self.button5.draw()
        self.button6.draw()
        self.button7.draw()
        self.button8.draw()
        self.button9.draw()
        self.button10.draw()
        self.button11.draw()
        self.button12.draw()


class Leaderboard_Display:
    """Class for the display of leaderboards, contains how the name and scores are written
    """

    def __init__(self, level_1: tuple, level_2: tuple, level_3: tuple, level_4: tuple, level_5: tuple, level_6: tuple, level_7: tuple, level_8: tuple, level_9: tuple, level_10: tuple, level_11: tuple, level_12: tuple):
        """Initializes the words and numbers to be displayed on the leaderboard

        Args:
            level_1 (tuple) => level_12 (tuple): contains the info stores on the leaderboard

        """
        self.index = 0
        self.level = [level_1,
                      level_2,
                      level_3,
                      level_4,
                      level_5,
                      level_6,
                      level_7,
                      level_8,
                      level_9,
                      level_10,
                      level_11,
                      level_12]
        self.level_names = ["level_1",
                            "level_2",
                            "level_3",
                            "level_4",
                            "level_5",
                            "level_6",
                            "level_7",
                            "level_8",
                            "level_9",
                            "level_10",
                            "level_11",
                            "level_12"]
        self.letters_asset = {
            "a": (0, 0, 104, 8, 8),
            "b": (0, 8, 104, 8, 8),
            "c": (0, 16, 104, 8, 8),
            "d": (0, 24, 104, 8, 8),
            "e": (0, 32, 104, 8, 8),
            "f": (0, 40, 104, 8, 8),
            "g": (0, 48, 104, 8, 8),
            "h": (0, 56, 104, 8, 8),
            "i": (0, 64, 104, 8, 8),
            "j": (0, 72, 104, 8, 8),
            "k": (0, 80, 104, 8, 8),
            "l": (0, 88, 104, 8, 8),
            "m": (0, 96, 104, 8, 8),
            "n": (0, 104, 104, 8, 8),
            "o": (0, 112, 104, 8, 8),
            "p": (0, 120, 104, 8, 8),
            "q": (0, 128, 104, 8, 8),
            "r": (0, 136, 104, 8, 8),
            "s": (0, 144, 104, 8, 8),
            "t": (0, 152, 104, 8, 8),
            "u": (0, 160, 104, 8, 8),
            "v": (0, 168, 104, 8, 8),
            "w": (0, 176, 104, 8, 8),
            "x": (0, 192, 104, 8, 8),
            "y": (0, 184, 104, 8, 8),
            "z": (0, 192, 96, 8, 8),
            "0": (0, 0, 96, 6, 8),
            "1": (0, 8, 96, 6, 8),
            "2": (0, 16, 96, 6, 8),
            "3": (0, 24, 96, 6, 8),
            "4": (0, 32, 96, 6, 8),
            "5": (0, 40, 96, 6, 8),
            "6": (0, 48, 96, 6, 8),
            "7": (0, 56, 96, 6, 8),
            "8": (0, 64, 96, 6, 8),
            "9": (0, 72, 96, 6, 8),
        }

    def draw(self):
        """Draws the names and scores on the screen,
        it draws the name letter by letter and the scores number by number
        """
        data = self.level[self.index]
        offset_name_y = 0
        offset_stage_x = 0
        for letter in self.level_names[self.index]:
            if letter != "_":
                letter = letter.lower()
                pyxel.blt(195 + offset_stage_x, 50, *self.letters_asset[letter], scale=2)
            offset_stage_x += 16
        for user, move in data:
            str_move = str(move)
            offset_name_x = 0
            offset_num_x = 0
            for letter in user:
                pyxel.blt(155 + offset_name_x, 75 + offset_name_y, *self.letters_asset[letter], scale=1.5)
                offset_name_x += 12

            for num in str_move:  # 283
                pyxel.blt(283 + offset_num_x, 75 + offset_name_y, *self.letters_asset[num], scale=1.5)
                offset_num_x += 12
            offset_name_y += 16
