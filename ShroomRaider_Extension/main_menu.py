try:
    import msvcrt
except ModuleNotFoundError:
    pass
import os
import sqlite3
import sys

import leaderboard.leaderboard_db as db


class MainMenu:
    """A class to run the game's main menu.

    Attributes
    ----------
    title_shroom : list[str]
        contains the ASCII art for "Shroom"
    title_raider : list[str]
        contains the ASCII art for "Raider"
    leaderboard_titles : tuple[str]
        contains the titles for the leaderboard display
    exit_game : bool
        if the main menu is ran from the shroom raider script, this bool tells it to quit the game
    main_menu_running : bool
        used for the loop of the main menu between update and display
    selected_level : bool
        detects if the player has selected a level from the main menu
    terminal_length : os
        used for determining terminal size to center the title and options
    current_option : int
        used to change what index or option the user is on
    current_index : int
        used to keep the index or option the user was on
    current_menu : int
        used to identify which menu the player is on: main menu, play or leaderboard
    lower_bound : int
        used to identify the first option the user can select
    upper_bound : int
        used to identify the last option the user can select
    leaderboard_index : int
        used to keep track which leaderboard the player is viewing
    char : str
        used to identify the user's current input
    previous_char : str
        used to track the previous input of the user
    main_options : tuple[tuple]
        contains the options the user can select in any menu

    Methods
    -------
    update:
        Constantly checks if the user has pressed a keyboard input
    identify_selected_option:
        Checks which index and option the player is currently on and changes the menu
    grab_user_key:
        Grabs the user's input from the keyboard
    display_leaderboard:
        Grabs the usernames from the leaderboard database
    display:
        Updates the text displayed on the terminal
    print_options:
        Prints the options of the menu on the terminal
    clear_board:
        Clears the terminal

    """

    def __init__(self) -> None:
        """Initialize all variables needed to run main menu."""
        self.title_shroom: list[str] = [
r" $$$$$$\  $$\                                                   ",
r"$$  __$$\ $$ |                                                  ",
r"$$ /  \__|$$$$$$$\   $$$$$$\   $$$$$$\   $$$$$$\  $$$$$$\$$$$\  ",
r"\$$$$$$\  $$  __$$\ $$  __$$\ $$  __$$\ $$  __$$\ $$  _$$  _$$\ ",
r" \____$$\ $$ |  $$ |$$ |  \__|$$ /  $$ |$$ /  $$ |$$ / $$ / $$ |",
r"$$\   $$ |$$ |  $$ |$$ |      $$ |  $$ |$$ |  $$ |$$ | $$ | $$ |",
r"\$$$$$$  |$$ |  $$ |$$ |      \$$$$$$  |\$$$$$$  |$$ | $$ | $$ |",
r" \______/ \__|  \__|\__|       \______/  \______/ \__| \__| \__|"]

        self.title_raider: str = [
r"$$$$$$$\            $$\       $$\                     ",
r"$$  __$$\           \__|      $$ |                    ",
r"$$ |  $$ | $$$$$$\  $$\  $$$$$$$ | $$$$$$\   $$$$$$\  ",
r"$$$$$$$  | \____$$\ $$ |$$  __$$ |$$  __$$\ $$  __$$\ ",
r"$$  __$$<  $$$$$$$ |$$ |$$ /  $$ |$$$$$$$$ |$$ |  \__|",
r"$$ |  $$ |$$  __$$ |$$ |$$ |  $$ |$$   ____|$$ |      ",
r"$$ |  $$ |\$$$$$$$ |$$ |\$$$$$$$ |\$$$$$$$\ $$ |      ",
r"\__|  \__| \_______|\__| \_______| \_______|\__|      "]

        self.leaderboard_titles: tuple[str] = ("Level 1", "Level 2", "Level 3", "Level 4", "Level 5", "Level 6")

        if __name__ != "__main__":
            self.exit_game: bool = False

        self.main_menu_running: bool = True

        self.selected_level: bool = False

        self.terminal_length: os = None

        self.current_option: int = 0

        self.current_index: int = 0

        self.current_menu: int = 0

        self.lower_bound: int = 0

        self.upper_bound: int = 2

        self.leaderboard_index: int = 0

        self.previous_char: str = ""

        self.main_options: tuple[tuple] = (("Play", "Leaderboard", "Quit"),
                             ("Level 1", "Level 2", "Level 3", "Level 4", "Level 5", "Level 6", "Back"),
                             (self.display_leaderboard("level1"),
                              self.display_leaderboard("level2"),
                              self.display_leaderboard("level3"),
                              self.display_leaderboard("level4"),
                              self.display_leaderboard("level5"),
                              self.display_leaderboard("level6")))
        if __name__ == "__main__":
            while self.main_menu_running:
                self.update()
                self.display()

    def update(self) -> None:
        """Grabs user input from the keyboard and moves the menu pointer."""
        self.char: str = self.grab_user_key()
        if self.char == "w" and self.current_option > self.lower_bound:
            self.previous_char = "w"
            self.current_option -= 1
        elif self.char == "s" and self.current_option < self.upper_bound:
            self.previous_char = "s"
            self.current_option += 1
        elif self.char in {"e", "p", " "}:
            self.identify_selected_option()
        elif self.current_menu == 2 and self.char == "a" and self.leaderboard_index > 0:
            self.leaderboard_index -= 1
        elif self.current_menu == 2 and self.char == "d" and self.leaderboard_index < 5:
            self.leaderboard_index += 1
        else:
            self.previous_char = self.char

    def identify_selected_option(self) -> None:
        """Change the menu based on the selected button."""
        if self.current_menu == 0 and self.current_option == 0:
            self.current_index = 0
            self.current_option = 0
            self.current_menu = 1
            self.upper_bound = 6
        elif self.current_menu == 0 and self.current_option == 1:
            self.current_index = 0
            self.current_option = 0
            self.current_menu = 2
            self.upper_bound = 0
        elif self.current_menu == 0 and self.current_option == 2:
            print("Goodbye")
            self.main_menu_running = False
            self.exit_game = True
        elif self.current_menu == 1 and 0 <= self.current_option < 6:
            self.selected_level = True
            self.main_menu_running = False
        elif (self.current_menu == 1 and self.current_option == 6) or self.current_menu == 2:
            self.current_index = 0
            self.current_option = 0
            self.current_menu = 0
            self.upper_bound = 2

    def grab_user_key(self) -> tuple[str]:
        """Grabs user's keyboard inputs.

        Returns
        -------
            str: the user input converted to string

        """
        if sys.platform.startswith("win"):
            if msvcrt.kbhit():
                return msvcrt.getch().decode().lower()
            return None
        else:
            user_input = input("Navigate the menu: ").lower()
            if 0 < len(user_input) < 2:
                return user_input
            else:
                print("Invalid move, must be 1 character")
                return None

    def display_leaderboard(self, level: str) -> tuple:
        """Display the leaderboard and loads the top 10 users with the least amount of moves.

        Args:
            level (str): string name of the level input

        Returns:
            tuple: Returns the username and moves

        """
        try:
            connection = db.get_connection('leaderboard/leaderboard.db')
        except sqlite3.OperationalError:
            connection = db.get_connection('ShroomRaider_Extension/leaderboard/leaderboard.db')
        cur = connection.cursor()
        try:
            level_leaderboard = db.output_leaderboard(cur, level)
        finally:
            if connection:
                connection.close()
        return level_leaderboard

    def display(self) -> None:
        """Display the title in the center of the terminal."""
        if self.terminal_length is None or self.terminal_length != os.get_terminal_size()\
              or self.char != self.previous_char or self.current_index != self.current_option:
            self.clear_board()
            self.terminal_length = os.get_terminal_size()
            for line in self.title_shroom:
                print(line.center(self.terminal_length.columns))
            for line in self.title_raider:
                print(line.center(self.terminal_length.columns))

            self.print_options()

        self.current_index = self.current_option

    def print_options(self) -> None:
        """Display the options underneath the title."""
        if self.current_menu == 2:
            print("\n", self.leaderboard_titles[self.leaderboard_index].center(self.terminal_length.columns), "\n")
            for name, moves in self.main_options[self.current_menu][self.leaderboard_index]:
                leaderboard_row: str = f"{name}{" " * (20 - len(name))}     {moves}{" " * (5 - len(str(moves)))}\n"
                print(leaderboard_row.center(self.terminal_length.columns))
            print("\n\n")
            print("previous level: A, next level D".center(self.terminal_length.columns))
            print("\n\n")
            print(">_Back".center(self.terminal_length.columns))
        else:
            print("\n")
            for index, line in enumerate(self.main_options[self.current_menu]):
                option = (">_" if index == self.current_option else " ")
                print(f"{(option + line).center(self.terminal_length.columns)}\n")

    def clear_board(self) -> None:
        """Clear the terminal."""
        print("\033[H\033[2J", end="")


if __name__ == "__main__":
    MainMenu()
