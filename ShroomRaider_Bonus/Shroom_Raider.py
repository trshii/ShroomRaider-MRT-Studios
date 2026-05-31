import pyxel
from Game_Engine import Game
from Main_Menu import Main_Menu
from parse import parse_level


class ShroomRaider:
    def __init__(self):
        self.state = "main_menu"
        pyxel.init(1920 // 4, 1080 // 4, "SHRUUM SOOCKER", display_scale=3)

        pyxel.fullscreen(True)
        pyxel.colors[2] = 0x9AF764
        pyxel.load("world_assets.pyxres", exclude_sounds=True, exclude_musics=True)
        pyxel.load("sounds.pyxres", exclude_images=True, exclude_tilemaps=True)

        level_data = parse_level("debug_level.txt")
        rows = level_data.pop("rows")
        columns = level_data.pop("cols")

        self.time_offset_menu = 0
        self.state = "main_menu"
        self.main_menu = Main_Menu()
        self.game_engine = Game(level_data, rows, columns, "debug_level")

        pyxel.mouse(True)

        pyxel.run(self.update, self.draw)

    def update(self):
        if self.main_menu.change_state:
            self.main_menu.change_state = False
            pyxel.mouse(False)
            level_data = parse_level(self.main_menu.level_selected)
            rows = level_data.pop("rows")
            columns = level_data.pop("cols")
            self.state = "game_engine"
            self.game_engine = Game(level_data, rows, columns, self.main_menu.level)
        elif self.game_engine.change_state:
            self.game_engine.change_state = False
            pyxel.mouse(True)
            self.state = "main_menu"
            self.main_menu = Main_Menu()
            self.time_offset_menu = 10
            pyxel.stop(0)
            pyxel.stop(1)
        elif self.state == "main_menu":
            if self.time_offset_menu > 0:
                self.time_offset_menu -= 1
            else:
                self.main_menu.update()
        elif self.state == "game_engine":
            self.game_engine.update()

    def draw(self):
        if self.state == "main_menu":
            self.main_menu.draw()
        if self.state == "game_engine":
            self.game_engine.draw()


if __name__ == "__main__":
    ShroomRaider()
