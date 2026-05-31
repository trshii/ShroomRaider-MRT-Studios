import pyxel
from leaderboard import leaderboard_db as db
from menu_assets import Animation, Button, Leaderboard_Display, Window


class Main_Menu:
    """Creates a new application class for the Main Menu
    """

    def __init__(self):
        """Initializes the Main Menu and pyxel, the pyxel window, settings, and main menu assets
        Classes:
            Animation => Plays in the background of the main menu
            Button => Buttons the player can click
            Window => Windows the player can open
            Leaderboard Display => Displays the least amount of moves per level
        """
        if __name__ == "__main__":
            pyxel.init(1920 // 4, 1080 // 4, "SHRUUM SOOCKER", display_scale=3)
            pyxel.fullscreen(True)
            pyxel.colors[2] = 0x9AF764
            pyxel.load("world_assets.pyxres", exclude_sounds=True, exclude_musics=True)
            pyxel.load("sounds.pyxres", exclude_images=True, exclude_tilemaps=True)

        pyxel.mouse(True)
        pyxel.camera(0, 0)

        self.sun = Animation("sun", 64, 64, 0.5)
        self.laro = Animation("laro", 496, 224, 0.7)
        self.title = Animation("title", 211.5, 60, 1)

        self.play = Button("play", 221, 150, ([2, 96, 160, 32, 16], [2, 96, 176, 32, 16]))
        self.leaderboard = Button("leaderboard", 211.5, 190, ([2, 96, 192, 51, 16], [2, 96, 208, 51, 16]))
        self.controls = Button("controls", 217, 230, ([2, 96, 224, 40, 16], [2, 96, 240, 40, 16]))

        self.play_window = Window("play", 0, -300, 20, [2, 0, 0, 480, 270])
        self.controls_window = Window("controls", 0, -300, 20, [2, 0, 448, 480, 270])
        self.leaderboard_window = Window("leaderboard", 145, -300, 20, [2, 0, 1344, 192, 272])

        self.leaderboard_display = Leaderboard_Display(self.display_leaderboard("level_1"),
                                                       self.display_leaderboard("level_2"),
                                                       self.display_leaderboard("level_3"),
                                                       self.display_leaderboard("level_4"),
                                                       self.display_leaderboard("level_5"),
                                                       self.display_leaderboard("level_6"),
                                                       self.display_leaderboard("level_7"),
                                                       self.display_leaderboard("level_8"),
                                                       self.display_leaderboard("level_9"),
                                                       self.display_leaderboard("level_10"),
                                                       self.display_leaderboard("level_11"),
                                                       self.display_leaderboard("level_12"))

        self.change_state = False
        if __name__ == "__main__":
            pyxel.run(self.update, self.draw)

    def display_leaderboard(self, level):
        """Displays the leaderboard and loads the top 10 users with the least amount of moves

        Args:
            level (str): string name of the level input

        Returns:
            tuple: Returns the username and moves

        """
        connection = db.get_connection('leaderboard/leaderboard.db')
        cur = connection.cursor()
        try:
            level_leaderboard = db.output_leaderboard(cur, level)
        finally:
            if connection:
                connection.close()
        return level_leaderboard

    def update(self):
        """Updates the main menu to play animations, close/open windows, and update buttons
        """
        self.sun.sun_update()
        self.laro.laro_update()

        if not self.play.clicked and not self.leaderboard.clicked and not self.controls.clicked:
            self.check_buttons()

        if self.play.clicked:
            self.level_select()

        if self.play_window.hiding:
            self.hiding_play_window()

        if self.leaderboard.clicked:
            self.show_leaderboard_window()

        if self.leaderboard_window.hiding:
            self.hiding_leaderboard_window()

        if self.controls.clicked:
            self.controls_window_button()

        if self.controls_window.hiding:
            self.hiding_controls_window()

        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

    def hiding_play_window(self):
        """Hides the play window
        """
        self.play_window.play_window_update()
        if self.play_window.animation_done:
            self.play_window.animation_done = False
            self.play_window.hiding = False
            self.play.clicked = False

    def hiding_controls_window(self):
        """Hides the controls window
        """
        self.controls_window.controls_window_update()
        if self.controls_window.animation_done:
            self.controls_window.animation_done = False
            self.controls_window.hiding = False
            self.controls.clicked = False

    def hiding_leaderboard_window(self):
        """Hides the leaderboard window
        """
        self.leaderboard_window.leaderboard_window_update()
        if self.leaderboard_window.animation_done:
            self.leaderboard_window.animation_done = False
            self.leaderboard_window.hiding = False
            self.leaderboard.clicked = False

    def level_select(self):
        """Starts the play window/level select animation
        """
        self.play_window.play_window_update()
        if self.play_window.animation_done:
            if 32 <= pyxel.mouse_x <= 87 and 24 <= pyxel.mouse_y <= 47:
                self.play_window.asset[1] = 512
                if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                    self.play_window.hiding = True
                    self.play_window.animation_done = False
            else:
                self.play_window.asset[1] = 0
                self.play_window_button()

    def play_window_button(self):
        """Activates the buttons for the play window/level select
        """
        if 39 <= pyxel.mouse_x <= 85 and 113 <= pyxel.mouse_y <= 159:
            self.play_window.button1.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_1.txt"
                self.level = "level_1"
        else:
            self.play_window.button1.mouse_hovering = False
        if 105 <= pyxel.mouse_x <= 151 and 113 <= pyxel.mouse_y <= 159:
            self.play_window.button2.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_2.txt"
                self.level = "level_2"
        else:
            self.play_window.button2.mouse_hovering = False
        if 177 <= pyxel.mouse_x <= 223 and 113 <= pyxel.mouse_y <= 159:
            self.play_window.button3.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_3.txt"
                self.level = "level_3"
        else:
            self.play_window.button3.mouse_hovering = False
        if 249 <= pyxel.mouse_x <= 295 and 113 <= pyxel.mouse_y <= 159:
            self.play_window.button4.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_4.txt"
                self.level = "level_4"
        else:
            self.play_window.button4.mouse_hovering = False
        if 321 <= pyxel.mouse_x <= 367 and 113 <= pyxel.mouse_y <= 159:
            self.play_window.button5.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_5.txt"
                self.level = "level_5"
        else:
            self.play_window.button5.mouse_hovering = False
        if 393 <= pyxel.mouse_x <= 439 and 113 <= pyxel.mouse_y <= 159:
            self.play_window.button6.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_6.txt"
                self.level = "level_6"
        else:
            self.play_window.button6.mouse_hovering = False
        if 39 <= pyxel.mouse_x <= 85 and 188 <= pyxel.mouse_y <= 234:
            self.play_window.button7.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_7.txt"
                self.level = "level_7"
        else:
            self.play_window.button7.mouse_hovering = False
        if 105 <= pyxel.mouse_x <= 151 and 188 <= pyxel.mouse_y <= 234:
            self.play_window.button8.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_8.txt"
                self.level = "level_8"
        else:
            self.play_window.button8.mouse_hovering = False
        if 177 <= pyxel.mouse_x <= 223 and 188 <= pyxel.mouse_y <= 234:
            self.play_window.button9.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_9.txt"
                self.level = "level_9"
        else:
            self.play_window.button9.mouse_hovering = False
        if 249 <= pyxel.mouse_x <= 295 and 188 <= pyxel.mouse_y <= 234:
            self.play_window.button10.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_10.txt"
                self.level = "level_10"
        else:
            self.play_window.button10.mouse_hovering = False
        if 321 <= pyxel.mouse_x <= 367 and 188 <= pyxel.mouse_y <= 234:
            self.play_window.button11.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.change_state = True
                self.level_selected = "Level_11.txt"
                self.level = "level_11"
        else:
            self.play_window.button11.mouse_hovering = False
        if 393 <= pyxel.mouse_x <= 439 and 188 <= pyxel.mouse_y <= 234:
            self.play_window.button12.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                if __name__ != "__main__":
                    pyxel.playm(0, loop=True)
                self.change_state = True
                self.level_selected = "Level_12.txt"
                self.level = "level_12"
        else:
            self.play_window.button12.mouse_hovering = False

    def controls_window_button(self):
        """Plays the animation for the controls window
        """
        self.controls_window.controls_window_update()
        if self.controls_window.animation_done:
            if 32 <= pyxel.mouse_x <= 87 and 24 <= pyxel.mouse_y <= 47:
                self.controls_window.asset[1] = 512
                if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                    self.controls_window.hiding = True
                    self.controls_window.animation_done = False
            else:
                self.controls_window.asset[1] = 0

    def show_leaderboard_window(self):
        """Controls the leaderboard window functionalities
        - Shows the current level and the top 10 users and their moves
        - Allows to switch between levels
        - Can clear the leaderboard
        """
        self.leaderboard_window.leaderboard_window_update()
        if self.leaderboard_window.animation_done:
            if 153 <= pyxel.mouse_x <= 168 and 16 <= pyxel.mouse_y <= 39:
                self.leaderboard_window.asset[1] = 192
                if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                    self.leaderboard_window.hiding = True
                    self.leaderboard_window.animation_done = False
            elif 153 <= pyxel.mouse_x <= 168 and 232 <= pyxel.mouse_y <= 255:
                self.leaderboard_window.asset[1] = 384
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and self.leaderboard_display.index > 0:
                    self.leaderboard_display.index -= 1

            elif 313 <= pyxel.mouse_x <= 328 and 232 <= pyxel.mouse_y <= 255:
                self.leaderboard_window.asset[1] = 576
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and self.leaderboard_display.index < 11:
                    self.leaderboard_display.index += 1
            elif 218 <= pyxel.mouse_x <= 263 and 240 <= pyxel.mouse_y <= 247:
                self.leaderboard_window.asset[1] = 768
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    self.clear_leaderboard(self.leaderboard_display.level_names[self.leaderboard_display.index])
                    self.leaderboard_display.level[self.leaderboard_display.index] = self.display_leaderboard(self.leaderboard_display.level_names[self.leaderboard_display.index])
            else:
                self.leaderboard_window.asset[1] = 0

    def clear_leaderboard(self, level):
        """Clears the leaderboard for the level the user is currently viewing

        Args:
            level (str): string for the level name

        """
        connection = db.get_connection('leaderboard/leaderboard.db')
        try:
            db.clear_level_leaderboard(connection, level)
        finally:
            if connection:
                connection.close()

    def check_buttons(self):
        """Checks the 3 main buttons in the main menu for the input
        Play
        Leaderboards
        Controls
        """
        if 209 <= pyxel.mouse_x <= 264 and 146 <= pyxel.mouse_y <= 169:
            self.play.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.play.clicked = True
                self.play.mouse_hovering = False
                self.animation_done = False
        else:
            self.play.mouse_hovering = False

        if 190 <= pyxel.mouse_x <= 283 and 186 <= pyxel.mouse_y <= 209:
            self.leaderboard.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.leaderboard.clicked = True
                self.leaderboard.mouse_hovering = False
                self.animation_done = False
        else:
            self.leaderboard.mouse_hovering = False

        if 201 <= pyxel.mouse_x <= 272 and 226 <= pyxel.mouse_y <= 255:
            self.controls.mouse_hovering = True
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.controls.clicked = True
                self.controls.mouse_hovering = False
                self.animation_done = False
        else:
            self.controls.mouse_hovering = False

    def draw(self):
        """Draws all the assets on the screen
        """
        pyxel.cls(7)
        pyxel.bltm(0, 0, 0, 0, 0, 480, 270, colkey=1)
        self.sun.draw()
        self.laro.draw()
        self.title.draw()

        self.play.draw()
        self.leaderboard.draw()
        self.controls.draw()

        if self.play.clicked:
            self.play_window.draw()

        if self.controls.clicked:
            self.controls_window.draw()

        if self.leaderboard.clicked:
            self.leaderboard_window.draw()
            if self.leaderboard_window.animation_done:
                self.leaderboard_display.draw()


if __name__ == "__main__":
    Main_Menu()
