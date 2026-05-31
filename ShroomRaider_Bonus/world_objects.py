import pyxel


class Player:
    """Create an instance of the player with his related variables and states
    """

    def __init__(self, coordinates):
        """Initializes the Player class

        Args:
            coordinates (list): List of the current position of the player

        Variables:
            coordinates: list => Current position of the player
            target_coords: tuple => Position the player is trying to go to after a move
            x: float => x value for the drawing position of the player
            y: float => y value for the drawing position of the player
            speed: int => Determines how far the player moves
            asset_x:int => x value for the asset in the .pyxres
            asset_y:int => y value for the asset in the .pyxres
            direction: string => identifies which direction the player is going
            is_moving: bool => Determines if the player is moving and in the middle of an animation
            on_submarine:bool => Determines if the player has used his submarine item and entered a submarine state
            pressed_button:bool => Determines if the player has already pressed the switch so it cannot be turned on and off multiple times
            pressed_button_coordinate:tuple => Records the coordinate of the button pressed
            item: string => Determines the player's held item
            score: int => Determines how many mushrooms the player has collected
            num_of_moves:int => Determines how many steps the player has taken

        """
        self.coordinates = coordinates
        self.target_coords = tuple(self.coordinates)
        self.x = self.coordinates[0]
        self.y = self.coordinates[1]
        self.speed = 24
        self.asset_x = 0
        self.asset_y = 0
        self.direction = "down"
        self.is_moving = False
        self.pickup = False
        self.on_submarine = False
        self.pressed_button = False
        self.pressed_button_coordinate = ()
        self.item = ""
        self.score = 0
        self.num_of_moves = 0

    def update(self):
        """Checks any keyboard inputs to see the action of the player
        """
        if self.on_submarine:
            self.submarine_bobbing()
        else:
            self.asset_x = 0
        self.target_coords = tuple(self.coordinates)
        if pyxel.btn(pyxel.KEY_W):
            self.num_of_moves += 1
            self.target_coords = (self.target_coords[0], self.target_coords[1] - 1)
            self.asset_y = 72
            self.direction = "up"
            self.is_moving = True
        elif pyxel.btn(pyxel.KEY_S):
            self.num_of_moves += 1
            self.target_coords = (self.target_coords[0], self.target_coords[1] + 1)
            self.asset_y = 0
            self.direction = "down"
            self.is_moving = True
        elif pyxel.btn(pyxel.KEY_A):
            self.num_of_moves += 1
            self.target_coords = (self.target_coords[0] - 1, self.target_coords[1])
            self.asset_y = 24
            self.direction = "left"
            self.is_moving = True
        elif pyxel.btn(pyxel.KEY_D):
            self.num_of_moves += 1
            self.target_coords = (self.target_coords[0] + 1, self.target_coords[1])
            self.asset_y = 48
            self.direction = "right"
            self.is_moving = True
        elif pyxel.btn(pyxel.KEY_P):
            self.pickup = True

    def walking_animation(self):
        """Plays the walking animation after moving
        """
        if self.direction == "up" and self.asset_x < 72:
            self.asset_x += self.speed
            if self.asset_x % 48 != 0:
                self.y -= 0.5
        elif self.direction == "down" and self.asset_x < 72:
            self.coordinates = list(self.target_coords)
            self.asset_x += self.speed
            if self.asset_x % 48 != 0:
                self.y += 0.5
        elif self.direction == "left" and self.asset_x < 72:
            self.asset_x += self.speed
            if self.asset_x % 48 != 0:
                self.x -= 0.5
        elif self.direction == "right" and self.asset_x < 72:
            self.coordinates = list(self.target_coords)
            self.asset_x += self.speed
            if self.asset_x % 48 != 0:
                self.x += 0.5
        else:
            self.is_moving = False
            self.coordinates = list(self.target_coords)
            self.x, self.y = self.coordinates

    def submarine_animation(self):
        """Plays the submarine animation while moving underwater with the submarine item
        """
        if self.direction == "up" and self.y != self.target_coords[1]:
            self.submarine_bobbing()
            if self.asset_x % 48 != 0:
                self.y -= 0.5
        elif self.direction == "down" and self.y != self.target_coords[1]:
            self.coordinates = list(self.target_coords)
            self.submarine_bobbing()
            if self.asset_x % 48 != 0:
                self.y += 0.5
        elif self.direction == "left" and self.x != self.target_coords[0]:
            self.submarine_bobbing()
            if self.asset_x % 48 != 0:
                self.x -= 0.5
        elif self.direction == "right" and self.x != self.target_coords[0]:
            self.coordinates = list(self.target_coords)
            self.submarine_bobbing()
            if self.asset_x % 48 != 0:
                self.x += 0.5
        else:
            self.is_moving = False
            self.coordinates = list(self.target_coords)
            self.x, self.y = self.coordinates

    def submarine_bobbing(self):
        """Moves the submarine asset up and down
        """
        if pyxel.frame_count % 3 == 0:
            if self.asset_x == 120:
                self.asset_x = 144
            else:
                self.asset_x = 120

    def draw(self):
        """Draws the player character
        """
        pyxel.blt(self.x * self.speed, self.y * self.speed - 4, 0, self.asset_x, self.asset_y, 24, 24, colkey=1)


class Tiles:
    """Creates an instance of all the Tiles in the game board
    """

    def __init__(self, name: str, coordinates: set):
        """Initializes the Tiles, their names, coordinates, and asset

        Args:
            name (str): The name of the tile
            coordinates (set): The set of coordinates of the tile

        """
        self.name = name
        self.coordinates = coordinates
        if self.name == "open":
            self.asset = {"middle": (2, 0, 0, 24, 24),
                          "edge_left": (2, 24, 0, 32, 24),
                          "edge_right": (2, 64, 0, 32, 24),
                          "edge_up": (2, 96, 0, 24, 32),
                          "edge_down": (2, 128, 0, 24, 32),
                          "corner_UL": (2, 152, 0, 32, 32),
                          "corner_UR": (2, 184, 0, 32, 32),
                          "corner_DL": (2, 152, 32, 32, 32),
                          "corner_DR": (2, 184, 32, 32, 32),
                          "sides_ULD": (2, 152, 64, 32, 40),
                          "sides_URD": (2, 184, 64, 32, 40),
                          "sides_LUR": (2, 160, 104, 40, 32),
                          "sides_LDR": (2, 160, 136, 40, 32),
                          "sides_UD": (2, 120, 80, 24, 40),
                          "sides_LR": (2, 112, 48, 40, 24),
                          "no_sides": (2, 112, 120, 40, 40)}
        if self.name == "water":
            self.asset = [2, 0, 48, 24, 24]
        if self.name == "concrete":
            self.asset = [2, 0, 88, 24, 24]
        if self.name == "ice":
            self.asset = [2, 0, 112, 24, 24]
        if self.name == "lilypad":
            self.asset = [2, 0, 136, 24, 24]

    def __str__(self):
        return self.name

    def update(self):
        """Updates the sprite for tiles with animations
        """
        if (self.name == "water" or self.name == "concrete" or self.name == "lilypad") and pyxel.frame_count % 5 == 0:
            if self.asset[1] == 48:
                self.asset[1] = 0
            else:
                self.asset[1] += 24

    def draw(self, x: int, y: int):
        """Draws the Tile on a specific coordinate

        Args:
            x (int): x-coordinate of the draw function in the game engine
            y (int): y-coordinate of the draw function in the game engine

        """
        if self.name == "open":
            asset = self.identify_neighbors(x, y)
            pyxel.blt(*asset, colkey=0)
        else:
            pyxel.blt(x * 24, y * 24, *self.asset)

    def identify_neighbors(self, coord_x: int, coord_y: int):
        """Identifies which open tile asset to use by identifying how many neighboring tiles are also open tiles

        Args:
            coord_x (int): x-coordinate of the draw function in the game engine
            coord_y (int): y-coordinate of the draw function in the game engine

        Returns:
            tuple: returns the asset to be drawn for that coordinate

        """
        up_open, left_open, down_open, right_open = False, False, False, False
        if (coord_x, coord_y - 1) in self.coordinates:
            up_open = True
        if (coord_x, coord_y + 1) in self.coordinates:
            down_open = True
        if (coord_x - 1, coord_y) in self.coordinates:
            left_open = True
        if (coord_x + 1, coord_y) in self.coordinates:
            right_open = True

        if up_open and down_open and left_open and right_open:
            return (coord_x * 24, coord_y * 24) + self.asset["middle"]
        elif down_open and left_open and right_open:
            return (coord_x * 24, coord_y * 24 - 8) + self.asset["edge_up"]
        elif up_open and left_open and right_open:
            return (coord_x * 24, coord_y * 24) + self.asset["edge_down"]
        elif up_open and down_open and right_open:
            return (coord_x * 24 - 8, coord_y * 24) + self.asset["edge_left"]
        elif up_open and down_open and left_open:
            return (coord_x * 24, coord_y * 24) + self.asset["edge_right"]
        elif left_open and right_open:
            return (coord_x * 24, coord_y * 24 - 8) + self.asset["sides_UD"]
        elif up_open and down_open:
            return (coord_x * 24 - 8, coord_y * 24) + self.asset["sides_LR"]
        elif up_open and left_open:
            return (coord_x * 24, coord_y * 24) + self.asset["corner_DR"]
        elif up_open and right_open:
            return (coord_x * 24 - 8, coord_y * 24) + self.asset["corner_DL"]
        elif down_open and left_open:
            return (coord_x * 24, coord_y * 24 - 8) + self.asset["corner_UR"]
        elif down_open and right_open:
            return (coord_x * 24 - 8, coord_y * 24 - 8) + self.asset["corner_UL"]
        elif up_open:
            return (coord_x * 24 - 8, coord_y * 24) + self.asset["sides_LDR"]
        elif down_open:
            return (coord_x * 24 - 8, coord_y * 24 - 8) + self.asset["sides_LUR"]
        elif left_open:
            return (coord_x * 24, coord_y * 24 - 8) + self.asset["sides_URD"]
        elif right_open:
            return (coord_x * 24 - 8, coord_y * 24 - 8) + self.asset["sides_ULD"]
        else:
            return (coord_x * 24 - 8, coord_y * 24 - 8) + self.asset["no_sides"]


class Objects:
    """Creates an instance of all Objects in the game board
    """

    def __init__(self, name: str, coordinates: set):
        """Initializes the Objects and its variables and states

        Args:
            name (str): Name of the object
            coordinates (set): Set of coordinates of the object

        """
        self.name = name
        self.coordinates = coordinates
        if self.name == "rock":
            self.asset = (1, 0, 0, 24, 24)
        if self.name == "mushroom":
            self.asset = [1, 0, 80, 24, 24]
        if self.name == "open_door":
            self.asset = (1, 48, 0, 24, 24)
        if self.name == "closed_door":
            self.asset = [1, 72, 0, 24, 24]
        if self.name == "switch":
            self.asset = (1, 24, 0, 24, 24)

    def __str__(self):
        return self.name

    def update(self):
        """Plays the animation for specific objects with animations
        """
        if self.name == "mushroom" and pyxel.frame_count % 3 == 0:
            if self.asset[1] == 0 and self.asset[2] == 104:
                self.asset[2] = 80
            elif self.asset[1] == 216 and self.asset[2] == 80:
                self.asset[1] = 0
                self.asset[2] = 104
            else:
                self.asset[1] += 24
        elif self.name == "closed_door" and pyxel.frame_count % 2 == 0:
            if self.asset[1] == 120:
                self.asset[1] = 72
            else:
                self.asset[1] += 24

    def draw(self, x: int, y: int):
        """Draws the object at a specified coordinate

        Args:
            x (int): x-coordinate of the object specified at the game engine
            y (int): y-coordinate of the object specified at the game engine

        """
        if self.name == "tree":
            pyxel.blt(x * 24, (y * 24 - 10), 1, 0, 48, 24, 32, colkey=1)
        else:
            pyxel.blt(x * 24, y * 24, *self.asset, colkey=2)


class Items:
    """Creates an instance of all Items in the game board
    """

    def __init__(self, name: str, coordinates: set):
        """Initializes the Items and its variables and states

        Args:
            name (str): Name of the item
            coordinates (set): Set of coordinates of the item

        """
        self.name = name
        self.coordinates = coordinates
        if self.name == "axe":
            self.asset = (1, 0, 24, 24, 24)
        if self.name == "flamethrower":
            self.asset = (1, 24, 24, 24, 24)
        if self.name == "submarine":
            self.asset = (1, 48, 24, 24, 24)

    def __str__(self):
        return self.name

    def draw(self, x: int, y: int):
        """Draws the item at a specific coordinate

        Args:
            x (int): x-coordinate specified at the game engine
            y (int): y-coordinate specified at the game engine

        """
        pyxel.blt(x * 24, y * 24, *self.asset, colkey=1)


class UI:
    """Initializes the UI elements for the Game Engine
    """

    def __init__(self, ui_type: str, info):
        """Initializes all UI elements for the game board

        Args:
            ui_type (str): name of the UI element
            info (any): extra information the UI element needs 

        """
        self.ui_type = ui_type
        self.ui_info = info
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

        if ui_type == "menu":
            self.x = 0
            self.y = 0
            self.menu_animation_done = False
        if ui_type == "leaderboard":
            self.x = 0
            self.y = 0
            self.menu_animation_done = False
            self.asset = [2, 0, 896, 320, 128]
        if ui_type == "pickup_prompt":
            self.asset = (0, 0, 128, 64, 8)
        if ui_type == "mushroom_count":
            if len(str(info)) == 1:
                self.asset = (0, 0, 144, 96, 32)
            elif len(str(info)) == 2:
                self.asset = (0, 0, 176, 120, 32)
            else:
                self.asset = (0, 0, 208, 144, 32)
        if ui_type == "current_item":
            self.asset = [0, 144, 144, 32, 32]
        if ui_type == "total_score" or ui_type == "current_score":
            zero = (0, 0, 112, 10, 16)
            one = (0, 16, 112, 10, 16)
            two = (0, 32, 112, 10, 16)
            three = (0, 48, 112, 10, 16)
            four = (0, 64, 112, 10, 16)
            five = (0, 80, 112, 10, 16)
            six = (0, 96, 112, 10, 16)
            seven = (0, 112, 112, 10, 16)
            eight = (0, 128, 112, 10, 16)
            nine = (0, 144, 112, 10, 16)
            self.to_draw = info
            self.numbers = (zero, one, two, three, four, five, six, seven, eight, nine)

    def update(self, info):
        """Updates the info of a specific element to update it on the screen

        Args:
            info (any): Any information the UI needs

        """
        if self.ui_type == "current_score":
            self.ui_info = info
        if self.ui_type == "current_item":
            if info == "axe":
                self.asset[1] = 144
                self.asset[2] = 176
            elif info == "flamethrower":
                self.asset[1] = 144
                self.asset[2] = 208
            elif info == "submarine":
                self.asset[1] = 176
                self.asset[2] = 144
            else:
                self.asset[1] = 144
                self.asset[2] = 144

        if self.ui_type == "menu":
            if self.y <= info:
                self.y += 12
            else:
                self.menu_animation_done = True
                if 195 <= pyxel.mouse_x <= 284 and 155 <= pyxel.mouse_y <= 175:
                    self.asset[1] = 48
                elif 195 <= pyxel.mouse_x <= 284 and 191 <= pyxel.mouse_y <= 211:
                    self.asset[1] = 96
                else:
                    self.asset[1] = 0
        if self.ui_type == "leaderboard":
            if self.y <= info:
                self.y += 12
            else:
                self.menu_animation_done = True

    def draw(self, player_x, player_y):
        """Draws the UI elements on the screen

        Args:
            player_x (int): x-coordinate specified at the game engine
            player_y (int): y-coordinate specified at the game engine

        """
        if self.ui_type == "total_score" or self.ui_type == "current_score":
            if self.ui_type == "total_score":
                offset = (-5.95, -5.4, -4.9)[len(self.ui_info) - 1]
            if self.ui_type == "current_score":
                offset = -7
            for num in self.ui_info:
                number_asset = self.string_to_num(num)
                pyxel.blt((player_x + offset) * 24, (player_y - 4.15) * 24, *number_asset, colkey=1)
                offset += 0.5
        elif self.ui_type == "typing_name":
            offset = 0
            for letter in self.ui_info:
                pyxel.blt((player_x + offset), player_y, *self.letters_asset[letter], scale=2)
                offset += 16
        elif self.ui_type == "leaderboard_score":
            offset = 0
            for num in self.ui_info:
                pyxel.blt((player_x + offset), player_y, *self.letters_asset[num], scale=2)
                offset += 12
        elif self.ui_type == "menu":
            pyxel.blt(self.x, self.y, *self.asset, colkey=1, scale=3)
        elif self.ui_type == "leaderboard":
            pyxel.bltm(self.x, self.y, *self.asset, colkey=1)
        else:
            pyxel.blt(player_x, player_y, *self.asset, colkey=1)

    def string_to_num(self, num):
        """Converts a number into its asset in the .pyxres file

        Args:
            num (str): a number in string format

        Returns:
            tuple: tuple containing tuples of the assets information needed

        """
        if num == "0":
            return self.numbers[0]
        elif num == "1":
            return self.numbers[1]
        elif num == "2":
            return self.numbers[2]
        elif num == "3":
            return self.numbers[3]
        elif num == "4":
            return self.numbers[4]
        elif num == "5":
            return self.numbers[5]
        elif num == "6":
            return self.numbers[6]
        elif num == "7":
            return self.numbers[7]
        elif num == "8":
            return self.numbers[8]
        elif num == "9":
            return self.numbers[9]
