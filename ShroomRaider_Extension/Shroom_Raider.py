from game_engine import GameEngine
from main_menu import MainMenu
from parse import parse_args


class ShroomRaider:
    """A class to run both the main menu and the game engine simultaneously.

    Attributes
    ----------
    is_running : bool
        detects if the program is still running in the terminal
    levels : tuple[str]
        contains all the level files in order
    main_menu : MainMenu
        contains an instance of the main menu of the game

    """

    def __init__(self) -> None:
        """Construct all the needed attributes for the main menu and game engine to run."""
        self.is_running: bool = True

        self.levels: tuple[str] = ("level1.txt",
                                  "level2.txt",
                                  "level3.txt",
                                  "level4.txt",
                                  "level5.txt",
                                  "level6.txt")
        if args.file or args.output or args.moves:
            GameEngine("", args)
        else:
            while self.is_running:
                self.main_menu: MainMenu = MainMenu()

                while self.main_menu.main_menu_running:
                    self.main_menu_running()

                if self.main_menu.exit_game:
                    break

                GameEngine(self.levels[self.main_menu.current_option])

    def main_menu_running(self) -> None:
        """Loop to run the update and display of main menu. Changes to game engine once a level is selected."""
        if self.main_menu.exit_game:
            self.is_running = False
            return

        if self.main_menu.selected_level:
            return

        self.main_menu.update()
        self.main_menu.display()


if __name__ == "__main__":
    args = parse_args()
    ShroomRaider()
