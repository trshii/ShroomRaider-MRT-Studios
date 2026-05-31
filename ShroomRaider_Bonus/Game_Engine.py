import pyxel
from leaderboard import leaderboard_db as db
from parse import parse_args, parse_level
from world_objects import UI, Items, Objects, Player, Tiles


class Game:
    """_summary_This class starts the game engine and runs whichever file is specified. If
    the command prompt to run Game_Engine.py contains the argument -m <file.txt>, the game 
    engine will automatically parse the <file.txt> given. If not, it runs the default debug
    level text file.
    """

    def __init__(self, level_data: dict, rows: int, columns: int, level: str):
        """Initializes the window, level data from the parsed text file, rows, and columns.
        It also initializes the pyxel module and opens a window and sets up the mouse, 
        assets, and camera. It also calls on another function, restart game, to setup the
        game board.

        Args:
            level_data (dict): Input from the parse function. Turns an ASCII text file into
            a dictionary with the coordinates of world objects.
            rows (int): Numbers of rows
            columns (int): Numbers of columns
            level (str): The text file name as a string

        """
        self.level_data = level_data
        self.rows = rows
        self.columns = columns
        self.level = level

        self.sans = False

        if __name__ == "__main__":
            pyxel.init(1920 // 4, 1080 // 4, "Shroom Raider", display_scale=3)

            pyxel.fullscreen(True)
            pyxel.colors[2] = 0x9AF764
            pyxel.load("world_assets.pyxres", exclude_sounds=True, exclude_musics=True)
            pyxel.load("sounds.pyxres", exclude_images=True, exclude_tilemaps=True)
        pyxel.mouse(False)
        pyxel.camera(0, 0)

        self.change_state = False
        self.restart_game()
        if __name__ == "__main__":
            pyxel.run(self.update, self.draw)

    def restart_game(self):
        """Initializes the game board and creates instances of other classes. It also
        sets up some needed variables for the game to run.
        
        Variables:
            self.offset:tuple of int => Used for adjusting the game_board to be surrounded by water
            final_state:bool => Used for detecting if the game is finished
            game_state:bool => Used for transitioning from main menu to game engine
            start_menu:bool => Used for the logic of the window after losing/winning a game
            leaderboard_menu:bool => Used for the logic of the window of the leaderboard
            game_win:bool => Used to check if game was won or loss
            name:list of str => Used to record the input key strokes for the leaderboard
            added_to_leaderboard:bool => Makes sure that the user can only input one username per game won
            lilypad_to_remove: list => Contains coordinates for lilypads to be removed after player steps on them
            world_assets: dict => Contains all classes of Tiles, Objects, and Items 
            total_score: int => Number of mushrooms loaded in the level
            menu: UI => Menu window
            leaderboard: UI => Leaderboard window
            typing_name: => Keeps track of the typed name to display letters individually
            leaderboard_score => Keeps track of the number of moves the player made to display numbers individually
            ui: dict => Keeps track of all UI objects

        Class Instances Created:
            player:Player
            
            Tiles:
            Open Tile       - ASCII: "."
            Water Tile      - ASCII: "~"
            Concrete Tile   - ASCII: "_"
            Ice Tile        - ASCII: "I"
            Lilypad Tile    - ASCII: "B"
            
            Objects:
            Tree Object     - ASCII: "T"
            Rock Object     - ASCII: "R"
            Mushroom Object - ASCII: "+"
            Opened Door     - ASCII: "d"
            Closed Door     - ASCII: "D"
            Switch Object   - ASCII: "S"

            Items:
            Axe             - ASCII: "x"
            Flamethrower    - ASCII: "*"
            Submarine       - ASCII: "k"
        """
        pyxel.mouse(visible=False)

        self.offset = (12, 8)
        self.final_state = True
        self.game_state = True
        self.start_menu = False
        self.leaderboard_menu = False
        self.game_win = False
        self.name = []
        self.added_to_leaderboard = False

        player_coords = list(*self.level_data.get("L"))
        self.player = Player([player_coords[1] + self.offset[0], player_coords[0] + self.offset[1]])

        open_tile = Tiles("open", set(self.level_data.get('.', set())))
        open_tile.coordinates = self.center_the_island(open_tile.coordinates)

        water_tile = Tiles("water", set(self.level_data.get('~', set())))
        water_tile.coordinates = self.center_the_island(water_tile.coordinates)

        concrete_tile = Tiles("concrete", set(self.level_data.get('_', set())))
        concrete_tile.coordinates = self.center_the_island(concrete_tile.coordinates)

        ice_tile = Tiles("ice", set(self.level_data.get("I", set())))
        ice_tile.coordinates = self.center_the_island(ice_tile.coordinates)

        lilypad_tile = Tiles("lilypad", set(self.level_data.get("B", set())))
        lilypad_tile.coordinates = self.center_the_island(lilypad_tile.coordinates)
        self.lilypad_to_remove = []

        tree_object = Objects("tree", set(self.level_data.get('T', set())))
        tree_object.coordinates = self.center_the_island(tree_object.coordinates)

        rock_object = Objects("rock", set(self.level_data.get('R', set())))
        rock_object.coordinates = self.center_the_island(rock_object.coordinates)

        closed_door_object = Objects("closed_door", set(self.level_data.get("D", set())))
        closed_door_object.coordinates = self.center_the_island(closed_door_object.coordinates)

        open_door_object = Objects("open_door", set(self.level_data.get("d", set())))
        open_door_object.coordinates = self.center_the_island(open_door_object.coordinates)

        switch_object = Objects("switch", set(self.level_data.get("S", set())))
        switch_object.coordinates = self.center_the_island(switch_object.coordinates)

        mushroom_object = Objects("mushroom", set(self.level_data.get('+', set())))
        mushroom_object.coordinates = self.center_the_island(mushroom_object.coordinates)

        axe_item = Items("axe", set(self.level_data.get('x', set())))
        axe_item.coordinates = self.center_the_island(axe_item.coordinates)

        flamethrower_item = Items("flamethrower", set(self.level_data.get('*', set())))
        flamethrower_item.coordinates = self.center_the_island(flamethrower_item.coordinates)

        submarine_item = Items("submarine", set(self.level_data.get("k", set())))
        submarine_item.coordinates = self.center_the_island(submarine_item.coordinates)

        open_tile.coordinates.update(tree_object.coordinates,
                                     rock_object.coordinates,
                                     mushroom_object.coordinates,
                                     axe_item.coordinates,
                                     flamethrower_item.coordinates,
                                     submarine_item.coordinates,
                                     open_door_object.coordinates,
                                     closed_door_object.coordinates,
                                     switch_object.coordinates,
                                     (tuple(self.player.coordinates),))

        water_tile.coordinates.update((x, y) for x in range(self.columns + self.offset[0] * 2) for y in range(self.rows + self.offset[1] * 2) if (x, y) not in open_tile.coordinates | concrete_tile.coordinates | ice_tile.coordinates | lilypad_tile.coordinates)

        self.world_assets = {"open": open_tile,
                             "water": water_tile,
                             "tree": tree_object,
                             "rock": rock_object,
                             "mushroom": mushroom_object,
                             "axe": axe_item,
                             "flamethrower": flamethrower_item,
                             "concrete": concrete_tile,
                             "ice": ice_tile,
                             "lilypad": lilypad_tile,
                             "submarine": submarine_item,
                             "open_door": open_door_object,
                             "closed_door": closed_door_object,
                             "switch": switch_object}

        self.total_score = len(self.world_assets["mushroom"].coordinates)

        self.menu = UI("menu", None)
        self.leaderboard = UI("leaderboard", None)

        pickup_prompt = UI("pickup_prompt", self.player.item)
        mushroom_count = UI("mushroom_count", len(self.world_assets["mushroom"].coordinates))
        total_score = UI("total_score", str(self.total_score))
        current_score = UI("current_score", str(self.player.score))
        current_item = UI("current_item", self.player.item)
        self.typing_name = UI("typing_name", self.name)
        self.leaderboard_score = UI("leaderboard_score", str(self.player.num_of_moves))

        self.ui = {"pickup_prompt": pickup_prompt, "mushroom_count": mushroom_count, "total_score": total_score, "current_score": current_score, "current_item": current_item}

    def center_the_island(self, coordinates: set) -> set:
        """Centers the coordinates by adding the predetermined offset

        Args:
            coordinates (set): Set of coordinates for each Tile, Object, and Item

        Returns:
            set: New centered set of coordinates

        """
        return set((x + self.offset[0], y + self.offset[1]) for y, x in coordinates)

    def update(self):
        """Runs every 30 frames, acts as the main logic engine for Pyxel
        """
        self.leaderboard_score.ui_info = str(self.player.num_of_moves)
        if self.game_state:
            self.player_logic()

            self.collision_check()

            self.ui["current_item"].update(self.player.item)

            pyxel.camera((self.player.x - 9.5) * 24, (self.player.y - 5) * 24)

        self.play_animation()

        if self.start_menu:
            self.menu.update((self.player.y - 0.9) * 24)

        if not self.game_state and not self.start_menu:
            self.identify_win_or_lose()

        if self.leaderboard_menu:
            self.leaderboard_menu_logic()
        elif pyxel.btnp(pyxel.KEY_R):
            self.restart_game()
        elif pyxel.btnp(pyxel.KEY_Q) or (195 <= pyxel.mouse_x <= 284 and 191 <= pyxel.mouse_y <= 211 and pyxel.btn(pyxel.MOUSE_BUTTON_LEFT) and self.menu.menu_animation_done):
            if __name__ == "__main__":
                pyxel.quit()
            else:
                self.change_state = True
        elif 195 <= pyxel.mouse_x <= 284 and 155 <= pyxel.mouse_y <= 175 and pyxel.btn(pyxel.MOUSE_BUTTON_LEFT) and self.menu.menu_animation_done:
            if self.game_win and not self.added_to_leaderboard:
                self.leaderboard_menu = True
            elif not self.game_win:
                self.restart_game()

    def play_animation(self):
        """Changes the x value of the assets to play an animation
        """
        self.world_assets["mushroom"].update()
        self.world_assets["water"].update()
        self.world_assets["lilypad"].update()
        self.world_assets["closed_door"].update()

    def identify_win_or_lose(self):
        """Check to see if the player collected all mushrooms or died
        """
        if self.final_state:
            self.game_won()
            self.player.walking_animation()

            pyxel.camera((self.player.x - 9.5) * 24, (self.player.y - 5) * 24)
        else:
            self.game_over()

    def leaderboard_menu_logic(self):
        """Main logic for displaying and hiding the leaderboard window
        """
        self.leaderboard.update((self.player.y - 2.5) * 24)
        if self.leaderboard.menu_animation_done:
            self.identify_key_presses()
            self.typing_name.ui_info = self.name
        if 88 <= pyxel.mouse_x <= 103 and 88 <= pyxel.mouse_y <= 111:
            self.leaderboard.asset[2] = 1024
            if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
                self.leaderboard_menu = False
                self.leaderboard.x = (self.player.x - 6.15) * 24
                self.leaderboard.y = (self.player.y - 10) * 24
                self.leaderboard.menu_animation_done = False
        elif 192 <= pyxel.mouse_x <= 279 and 160 <= pyxel.mouse_y <= 190:
            self.leaderboard.asset[2] = 1152
            if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                self.process_leaderboard()
        else:
            self.leaderboard.asset[2] = 896

    def player_logic(self):
        """Main logic for player animations and movement
        """
        if not self.player.is_moving:
            self.player.update()
            if self.player.pickup and not self.player.item:
                self.item_pickup_logic()
        elif self.player.item == "submarine" and self.player.on_submarine:
            self.player.submarine_animation()
        elif pyxel.frame_count % 2 == 0:
            self.player.walking_animation()

    def item_pickup_logic(self):
        """Main logic to check if the player can pick-up any items
        """
        player_coordinates = tuple(self.player.coordinates)
        if player_coordinates in self.world_assets["axe"].coordinates:
            pyxel.play(2, 20)
            self.world_assets["axe"].coordinates.remove(player_coordinates)
            self.player.item = "axe"
        if player_coordinates in self.world_assets["flamethrower"].coordinates:
            pyxel.play(2, 20)
            self.world_assets["flamethrower"].coordinates.remove(player_coordinates)
            self.player.item = "flamethrower"
        if player_coordinates in self.world_assets["submarine"].coordinates:
            pyxel.play(2, 20)
            self.world_assets["submarine"].coordinates.remove(player_coordinates)
            self.player.item = "submarine"
        self.player.pickup = False

    def collision_check(self):
        """Main logic system for collision with Tiles, Objects and Items
        """
        player_coords = tuple(self.player.coordinates)

        self.lilypad_logic(player_coords)

        if player_coords in self.world_assets["ice"].coordinates:
            self.ice_logic()
        if self.player.target_coords in self.world_assets["tree"].coordinates:
            self.tree_logic()
        elif self.player.target_coords in self.world_assets["rock"].coordinates:
            self.rock_logic()

        elif self.player.target_coords in self.world_assets["mushroom"].coordinates:
            pyxel.play(2, 22)
            self.player.score += 1
            self.world_assets["mushroom"].coordinates.remove(self.player.target_coords)
            self.ui["current_score"].update(str(self.player.score))

        elif self.player.target_coords in self.world_assets["switch"].coordinates and not self.player.pressed_button and self.player.is_moving:
            pyxel.play(2, 13)
            self.player.pressed_button = True
            self.player.pressed_button_coordinate = self.player.target_coords
            self.world_assets["closed_door"].coordinates, self.world_assets["open_door"].coordinates = self.world_assets["open_door"].coordinates, self.world_assets["closed_door"].coordinates

        elif self.player.pressed_button and (player_coords != self.player.pressed_button) and not self.player.is_moving:
            self.player.pressed_button = False

        elif self.player.target_coords in self.world_assets["water"].coordinates:
            if self.player.item == "submarine":
                pyxel.play(3, 18)
                self.player.on_submarine = True
            else:
                pyxel.play(2, 21)
                self.play_remaining_frames()

        elif self.player.target_coords in self.world_assets["closed_door"].coordinates:
            pyxel.play(2, 16)
            self.play_remaining_frames()

        elif self.player.on_submarine and self.player.target_coords not in self.world_assets["water"].coordinates:
            self.player.item = ""
            self.player.on_submarine = False

        if self.player.score == self.total_score:
            self.frame_count = 0
            self.final_state = True
            self.game_won()


    def lilypad_logic(self, player_coords: tuple):
        """Main logic for Laro colliding with lilypads

        Args:
            player_coords (tuple): Player's current coordinates

        """
        if player_coords in self.world_assets["lilypad"].coordinates and player_coords not in self.lilypad_to_remove:
            self.lilypad_to_remove.append(player_coords)

        if self.lilypad_to_remove and player_coords != self.lilypad_to_remove[0] and not self.player.is_moving:
            try:
                self.world_assets["lilypad"].coordinates.remove(self.lilypad_to_remove[0])
            finally:
                self.world_assets["water"].coordinates.add(self.lilypad_to_remove[0])
                self.lilypad_to_remove.pop(0)

    def ice_logic(self):
        """Main logic for Laro colliding with ice tiles
        """
        if self.player.direction == "up" and (self.player.target_coords[0], self.player.target_coords[1] - 1) not in self.world_assets["tree"].coordinates and not self.player.is_moving:
            self.player.target_coords = (self.player.target_coords[0], self.player.target_coords[1] - 1)
            self.player.asset_y = 72
            self.player.direction = "up"
            self.player.is_moving = True
        elif self.player.direction == "down" and (self.player.target_coords[0], self.player.target_coords[1] + 1) not in self.world_assets["tree"].coordinates and not self.player.is_moving:
            self.player.target_coords = (self.player.target_coords[0], self.player.target_coords[1] + 1)
            self.player.asset_y = 0
            self.player.direction = "down"
            self.player.is_moving = True
        elif self.player.direction == "left" and (self.player.target_coords[0] - 1, self.player.target_coords[1]) not in self.world_assets["tree"].coordinates and not self.player.is_moving:
            self.player.target_coords = (self.player.target_coords[0] - 1, self.player.target_coords[1])
            self.player.asset_y = 24
            self.player.direction = "left"
            self.player.is_moving = True
        elif self.player.direction == "right" and (self.player.target_coords[0] + 1, self.player.target_coords[1]) not in self.world_assets["tree"].coordinates and not self.player.is_moving:
            self.player.target_coords = (self.player.target_coords[0] + 1, self.player.target_coords[1])
            self.player.asset_y = 48
            self.player.direction = "right"
            self.player.is_moving = True

    def tree_logic(self):
        """Main logic for Laro colliding with Trees
        """
        if self.player.item == "axe":
            self.use_axe()
        elif self.player.item == "flamethrower":
            self.use_flamethrower()
        else:
            self.player.num_of_moves -= 1
            self.player.target_coords = self.player.coordinates
            self.player.is_moving = False

    def rock_logic(self):
        """Main logic for Laro colliding with Rocks
        """
        direction = self.player.direction
        if direction == "up":
            can_move, water_to_concrete, coordinate = self.check_coordinate((self.player.target_coords[0], self.player.target_coords[1] - 1))
        if direction == "down":
            can_move, water_to_concrete, coordinate = self.check_coordinate((self.player.target_coords[0], self.player.target_coords[1] + 1))
        if direction == "left":
            can_move, water_to_concrete, coordinate = self.check_coordinate((self.player.target_coords[0] - 1, self.player.target_coords[1]))
        if direction == "right":
            can_move, water_to_concrete, coordinate = self.check_coordinate((self.player.target_coords[0] + 1, self.player.target_coords[1]))
        if can_move:
            pyxel.play(2, 17)
            self.world_assets["rock"].coordinates.remove(self.player.target_coords)
            self.world_assets["rock"].coordinates.add(coordinate)
        else:
            self.player.num_of_moves -= 1
            self.player.target_coords = self.player.coordinates
            self.player.is_moving = False
        if water_to_concrete:
            pyxel.play(3, 18)
            try:
                self.world_assets["water"].coordinates.remove(coordinate)
            except KeyError:
                self.world_assets["lilypad"].coordinates.remove(coordinate)
            self.world_assets["concrete"].coordinates.add(coordinate)
            self.world_assets["rock"].coordinates.remove(coordinate)

    def use_axe(self):
        """Laro using the Axe if he has picked it up
        """
        pyxel.play(2, 15)
        self.world_assets["tree"].coordinates.remove(self.player.target_coords)
        self.player.item = ""

    def use_flamethrower(self):
        """Laro using the Flamethrower if he has picked it up
        """
        pyxel.play(2, 14)
        burned = set()
        stack = [self.player.target_coords]
        while stack:
            i, j = stack.pop()
            if (i, j) in burned or (i, j) not in self.world_assets["tree"].coordinates:
                continue
            self.world_assets["tree"].coordinates.discard((i, j))
            burned.add((i, j))
            for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                ni, nj = i + di, j + dj
                if (ni, nj) in self.world_assets["tree"].coordinates:
                    stack.append((ni, nj))
        self.player.item = ""

    def check_coordinate(self, coordinate: tuple):
        """Checks the coordinate past the rock to see if Laro can push the rock

        Args:
            coordinate (tuple): Coordinate of the tile in front of the rock

        Returns:
            Bool => If the rock can move
            Bool => If the rock turns a water into concrete
            Tuple => New coordinate of the rock

        """
        if coordinate in self.world_assets["water"].coordinates or coordinate in self.world_assets["lilypad"].coordinates:
            return True, True, coordinate
        if coordinate in self.world_assets["open_door"].coordinates | self.world_assets["closed_door"].coordinates | ((self.world_assets["open"].coordinates | self.world_assets["concrete"].coordinates | self.world_assets["ice"].coordinates) - set(coordinate for item in self.world_assets.values() if not isinstance(item, Tiles) for coordinate in item.coordinates)):
            return True, False, coordinate
        else:
            return False, False, coordinate

    def play_remaining_frames(self):
        """Play the remaining animation frames before showing the final losing state
        """
        if ((self.player.direction == "right" or self.player.direction == "down") and ((int(self.player.x), int(self.player.y)) in self.world_assets["water"].coordinates or (int(self.player.x), int(self.player.y)) in self.world_assets["closed_door"].coordinates)) or ((self.player.direction == "left" or self.player.direction == "up") and ((pyxel.ceil(self.player.x), pyxel.ceil(self.player.y)) in self.world_assets["water"].coordinates or (pyxel.ceil(self.player.x), pyxel.ceil(self.player.y)) in self.world_assets["closed_door"].coordinates)):
            self.frame_count = 0
            self.final_state = False
            self.game_over()

    def game_over(self):
        """Controls the game after the player has lost
        """
        pyxel.mouse(visible=True)
        self.game_state = False
        self.frame_count += 1
        if self.frame_count >= 15:
            self.player.asset_x = 96
            self.player.asset_y = 0
            self.menu.asset = [1, 0, 192, 48, 64]
            self.menu.x = (self.player.x - 0.5) * 24
            self.menu.y = (self.player.y - 10) * 24
            self.start_menu = True
            if self.level == "level_12":
                self.sans = True

    def game_won(self):
        """Controls the game after the player has won
        """
        pyxel.mouse(visible=True)
        self.game_win = True
        self.game_state = False
        self.frame_count += 1
        if self.frame_count >= 14:
            self.player.asset_x = 96
            self.player.asset_y = 24
            self.menu.asset = [1, 0, 128, 48, 64]
            self.menu.x = (self.player.x - 0.5) * 24
            self.menu.y = (self.player.y - 10) * 24
            self.leaderboard.x = (self.player.x - 6.15) * 24
            self.leaderboard.y = (self.player.y - 10) * 24
            self.start_menu = True

    def identify_key_presses(self):
        """Converts keyboard inputs into strings for the leaderboard
        """
        if len(self.name) < 10:
            if pyxel.btnp(pyxel.KEY_A):
                self.name.append("a")
            elif pyxel.btnp(pyxel.KEY_B):
                self.name.append("b")
            elif pyxel.btnp(pyxel.KEY_C):
                self.name.append("c")
            elif pyxel.btnp(pyxel.KEY_D):
                self.name.append("d")
            elif pyxel.btnp(pyxel.KEY_E):
                self.name.append("e")
            elif pyxel.btnp(pyxel.KEY_F):
                self.name.append("f")
            elif pyxel.btnp(pyxel.KEY_G):
                self.name.append("g")
            elif pyxel.btnp(pyxel.KEY_H):
                self.name.append("h")
            elif pyxel.btnp(pyxel.KEY_I):
                self.name.append("i")
            elif pyxel.btnp(pyxel.KEY_J):
                self.name.append("j")
            elif pyxel.btnp(pyxel.KEY_K):
                self.name.append("k")
            elif pyxel.btnp(pyxel.KEY_L):
                self.name.append("l")
            elif pyxel.btnp(pyxel.KEY_M):
                self.name.append("m")
            elif pyxel.btnp(pyxel.KEY_N):
                self.name.append("n")
            elif pyxel.btnp(pyxel.KEY_O):
                self.name.append("o")
            elif pyxel.btnp(pyxel.KEY_P):
                self.name.append("p")
            elif pyxel.btnp(pyxel.KEY_Q):
                self.name.append("q")
            elif pyxel.btnp(pyxel.KEY_R):
                self.name.append("r")
            elif pyxel.btnp(pyxel.KEY_S):
                self.name.append("s")
            elif pyxel.btnp(pyxel.KEY_T):
                self.name.append("t")
            elif pyxel.btnp(pyxel.KEY_U):
                self.name.append("u")
            elif pyxel.btnp(pyxel.KEY_V):
                self.name.append("v")
            elif pyxel.btnp(pyxel.KEY_W):
                self.name.append("w")
            elif pyxel.btnp(pyxel.KEY_X):
                self.name.append("x")
            elif pyxel.btnp(pyxel.KEY_Y):
                self.name.append("y")
            elif pyxel.btnp(pyxel.KEY_Z):
                self.name.append("z")
        if pyxel.btnp(pyxel.KEY_BACKSPACE) and self.name:
            self.name.pop()

    def process_leaderboard(self):
        """Inputs the information about the player name and number of moves into the SQL database
        """
        connection = db.get_connection('leaderboard/leaderboard.db')
        cur = connection.cursor()
        try:
            db.create_level_leaderboard(connection, self.level)
            db.insert_user(connection, self.level, "".join(self.name), self.player.num_of_moves)
        finally:
            db.output_leaderboard(cur, self.level)
            self.added_to_leaderboard = True
            self.leaderboard_menu = False
            if connection:
                connection.close()

    def display_leaderboard(self):
        """To display and output the leaderboard for a level
        """
        connection = db.get_connection('leaderboard/leaderboard.db')
        cur = connection.cursor()
        try:
            db.output_leaderboard(cur, self.level)
        finally:
            if connection:
                connection.close()

    def draw(self):
        """Draws the current game state per frame on the pyxel window
        """
        pyxel.bltm(-360, -360, 1, 0, 0, 1000, 1000)

        self.draw_island()

        self.draw_island_objects()

        self.draw_UI()

        if self.start_menu:
            self.menu.draw((self.player.x - 0.5) * 24, (self.player.y - 0.5) * 24)
            self.leaderboard_logic()
            if self.sans:
                pyxel.blt((self.player.x) * 24, (self.player.y - 1.5) * 24, 0, 232, 224, 24, 32, colkey=1)

    def draw_island(self):
        """Draws the Tiles first to create depth and to make sure these are at the bottom-most layer.
        Open tiles are generated separately for their unique and changing asset
        """
        for x in range(self.player.coordinates[0] - 11, self.player.coordinates[0] + 12):
            for y in range(self.player.coordinates[1] - 7, self.player.coordinates[1] + 8):
                coordinate = (x, y)
                if coordinate in self.world_assets["concrete"].coordinates:
                    self.world_assets["concrete"].draw(*coordinate)
                if coordinate in self.world_assets["water"].coordinates:
                    self.world_assets["water"].draw(*coordinate)
                if coordinate in self.world_assets["ice"].coordinates:
                    self.world_assets["ice"].draw(*coordinate)
                if coordinate in self.world_assets["lilypad"].coordinates:
                    self.world_assets["lilypad"].draw(*coordinate)

        # Open Tiles
        for x in range(self.player.coordinates[0] - 11, self.player.coordinates[0] + 12):
            for y in range(self.player.coordinates[1] - 7, self.player.coordinates[1] + 8):
                coordinate = (x, y)
                if coordinate in self.world_assets["open"].coordinates:
                    self.world_assets["open"].draw(*coordinate)

    def draw_island_objects(self):
        """Draws the Objects, Items, and the Player at their respective coordinates
        """
        for x in range(self.player.coordinates[0] - 11, self.player.coordinates[0] + 12):
            for y in range(self.player.coordinates[1] - 7, self.player.coordinates[1] + 8):
                coordinate = (x, y)

                if coordinate in self.world_assets["tree"].coordinates:
                    self.world_assets["tree"].draw(*coordinate)
                if coordinate in self.world_assets["rock"].coordinates:
                    self.world_assets["rock"].draw(*coordinate)
                if coordinate in self.world_assets["mushroom"].coordinates:
                    self.world_assets["mushroom"].draw(*coordinate)
                if coordinate in self.world_assets["open_door"].coordinates:
                    self.world_assets["open_door"].draw(*coordinate)
                if coordinate in self.world_assets["closed_door"].coordinates:
                    self.world_assets["closed_door"].draw(*coordinate)
                if coordinate in self.world_assets["switch"].coordinates:
                    self.world_assets["switch"].draw(*coordinate)

                if coordinate in self.world_assets["axe"].coordinates:
                    self.world_assets["axe"].draw(*coordinate)
                if coordinate in self.world_assets["flamethrower"].coordinates:
                    self.world_assets["flamethrower"].draw(*coordinate)
                if coordinate in self.world_assets["submarine"].coordinates:
                    self.world_assets["submarine"].draw(*coordinate)

                if coordinate == tuple(self.player.coordinates):
                    self.player.draw()

    def draw_UI(self):
        """Draws the player's UI
        """
        if tuple(self.player.target_coords) in (self.world_assets["axe"].coordinates | self.world_assets["flamethrower"].coordinates | self.world_assets["submarine"].coordinates) and not self.player.item:
            self.ui["pickup_prompt"].draw((self.player.x - 0.75) * 24, (self.player.y + 1.25) * 24)
        self.ui["mushroom_count"].draw((self.player.x - 9) * 24, (self.player.y - 4.5) * 24)
        self.ui["total_score"].draw(self.player.x, self.player.y)
        self.ui["current_score"].draw(self.player.x, self.player.y)
        self.ui["current_item"].draw((self.player.x - 9) * 24, (self.player.y - 2.9) * 24)

    def leaderboard_logic(self):
        """Logic for drawing the input in the leaderboard window
        """
        if self.leaderboard_menu:
            self.leaderboard.draw((self.player.x - 0.5) * 24, (self.player.y - 10) * 24)
            if self.leaderboard.menu_animation_done:
                self.typing_name.draw((self.player.x - 5) * 24, (self.player.y + 0.8) * 24)
                self.leaderboard_score.draw((self.player.x + 2.2) * 24, (self.player.y + 0.8) * 24)


if __name__ == "__main__":
    args = parse_args()
    level = args.file or "Level_3.txt"
    level_data = parse_level(level)
    rows = level_data.pop("rows")
    columns = level_data.pop("cols")
    Game(level_data, rows, columns, level[:-4])
