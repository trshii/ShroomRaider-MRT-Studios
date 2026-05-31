import sqlite3
from argparse import Namespace

try:  # in cases that shroom_raider.py is ran outside of its directory
    import ShroomRaider_Extension.leaderboard.leaderboard_db as db
    from ShroomRaider_Extension.assets import assets_dict
    from ShroomRaider_Extension.game_classes import Character, Items, Objects, RestartGameError, Tiles
    from ShroomRaider_Extension.parse import parse_args, parse_level, write_output
except ImportError:
    import leaderboard.leaderboard_db as db
    from assets import assets_dict
    from game_classes import Character, Items, Objects, RestartGameError, Tiles
    from parse import parse_args, parse_level, write_output


class GameEngine:
    """A class to run the game engine.

    Attribute
    ---------
    args : Namespace
        contains the file, moves, and outfile if arguments are provided
    level : str
        contains the file of the level to be opened
    retain_moves : list
        contains the moves if provided using the -m argument or moves from before a restart
    quit_game : bool
        determines if the player wants to quit
    restart_game : bool
        determines if the player wants to restart
    level_data : dict
        contains the information parsed from the level provided
    rows : int
        contains how many rows the game board has
    columns : int
        contains how many columns the game board has
    valid_moves : set
        contains all valid moves the player can make
    open_tile : Tiles
        contains all the information about the open tile
    water_tile : Tiles
        contains all the information about the water tile
    concrete_tile : Tiles
        contains all the information about the concrete tile
    tree_object : Objects
        contains all the information about the tree object
    rock_object : Objects
        contains all the information about the rock object
    mushroom_object : Objects
        contains all the information about the mushroom object
    axe_item : Items
        contains all the information about the axe item
    flamethrower_item : Items
        contains all the information about the flamethrower item
    laro_character : Character
        contains all the information about the player character
    world_objects : dict
        contains all the game entities in one dictionary
    grid : list[list]
        contains all the positions of each item, object, item, and character
    movement : tuple
        contains all the moves of the player

    Methods
    -------
    game_start:
        Establishes the core gameplay loop and variables regarding its state
    game_initializer:
        Initializes every tile, object, item, and character on the game grid
    stage_initializer:
        Creates the grid filled with open tiles
    stage_loader:
        Replaces coordinates with the appropriate tile, object, item, or character
    game_engine:
        Contains the loop where the player can enter moves and the game will display the current state of the grid
    clear_board:
        Clears the terminal
    grab_user_keys:
        Waits for the user's input for their move
    process_movement:
        Receives each the player's move and calls the appropriate function
    handle_pickup:
        Sets the character's item to the appropriate item on their current tile
    collision_check:
        Main logic of the game. Identifies the type of interaction and calls the appropriate function
    handle_rock_collision:
        Determines if the rock can be pushed by the character or not. Also determines the rock is pushed into water
    handle_tree_interaction:
        Checks if the character is currently holding an item they can use for the tree
    burn_connected_trees:
        Gathers all coordinates of trees adjacent to the first burnt tree after a flamethrower was used
    flip_screen_ui:
        Moves the character's position after their move was processed and reverts their old tile into the appropriate
        object
    game_over:
        Runs when the character drowns in water and handles all the function calls
    game_win:
        Runs when the character successfully collects all mushrooms. If the game engine was ran using shroom_raider.py,
        the user will be prompted for a name to be inserted in the leaderboard. Otherwise, it will lead to a restart
        prompt
    process_leaderboard:
        Inserts the name and number of moves into the leaderboard database
    grid_to_ascii:
        Converts the current grid back into ASCII characters

    """

    def __init__(self, level: str = "", args: Namespace | None = None) -> None:
        """Initialize the variables needed before the level is parsed.

        Args:
            level (str, optional): Contains the level name in .txt format. Defaults to "".
            args (Namespace | None, optional): Contains the arguments when ran with shroom_raider.py. Defaults to None.

        """
        self.clear_board()
        if __name__ == "__main__":
            self.args = parse_args()
        elif args is None:
            self.args = Namespace(file=None, moves=None, output=None)
        else:
            self.args = args
        if level:
            self.level = level
        else:
            self.level = "level1.txt"
        self.game_start()

    def game_start(self) -> None:
        """Start the game by establishing the game engine loop."""
        self.game_running: bool = True
        # Check for moves in argument
        if self.args.moves:
            self.retain_moves: list = list(self.args.moves)
            self.args.moves = None   # consume only once
        else:
            self.retain_moves: list = []
        while self.game_running:
            self.quit_game = False
            self.reset_game = False
            try:
                self.level_data: dict = parse_level(self.args.file or self.level)
                self.rows, self.columns = self.level_data.pop("rows"), self.level_data.pop("cols")
                self.game_initializer()
            except RestartGameError:
                continue

    # Initialization of main game objects and variables
    def game_initializer(self) -> None:
        """Initialize all game variables, world objects, and the game grid."""
        # Getting assets
        asset: dict = assets_dict()

        self.valid_moves = {"w", "a", "s", "d", "p", "!", "q"}

        # Loading of class:Tiles
        self.open_tile: Tiles = Tiles("open", asset["white_space"], '.', self.level_data.get('.', set()),
                                      is_deadly=False)
        self.water_tile: Tiles = Tiles("water", asset["water"], '~', self.level_data.get('~', set()), is_deadly=True)
        self.concrete_tile: Tiles = Tiles("concrete", asset["concrete"], '_', self.level_data.get('_', set()),
                                          is_deadly=False)

        # Loading of class:Objects
        self.tree_object: Objects = Objects("tree", asset["tree"], 'T', self.level_data.get('T', set()),
                                             is_movable=False, is_collectible=False)
        self.rock_object: Objects = Objects("rock", asset["rock"], 'R', self.level_data.get('R', set()),
                                            is_movable=True, is_collectible=False)
        self.mushroom_object: Objects = Objects("mushroom", asset["mushroom"], '+', self.level_data.get('+', set()),
                                                is_movable=False, is_collectible=True)

        # Loading of class:Items
        self.axe_item: Items = Items("axe", asset["axe"], 'x', self.level_data.get('x', set()))
        self.flamethrower_item: Items = Items("flamethrower", asset["fire"], '*', self.level_data.get('*', set()))

        # MC Starting position
        self.laro_character: Character = Character('laro', asset['main_character'], 'L',
                                                   self.level_data.get('L', set()), 0, 0, None)

        # For stage loader to iterate through
        self.world_objects: dict = {".": self.open_tile,
                            "~": self.water_tile,
                            "_": self.concrete_tile,
                            "T": self.tree_object,
                            "R": self.rock_object,
                            "+": self.mushroom_object,
                            "x": self.axe_item,
                            "*": self.flamethrower_item,
                            "L": self.laro_character}

        # Making of open board
        self.stage_initializer()

        # Player Information
        for (i, j) in self.laro_character.coordinates:
            self.laro_character.coordinates = [i, j]

        self.game_engine()

    # Starts the main grid out full of '.'
    def stage_initializer(self) -> None:
        """Initialize the game grid filled with open tiles."""
        self.grid = [[self.world_objects["."] for _ in range(self.columns)] for _ in range(self.rows)]
        self.stage_loader()

    # Loads in the proper objects into the grid
    def stage_loader(self) -> None:
        """Load world objects into the game grid."""
        for value in self.world_objects.values():
            for i, j in value.coordinates:
                self.grid[i][j] = value

    def game_engine(self) -> None:
        """Run the game loop with user input and display."""
        while True:
            self.clear_board()
            print("\n".join("".join(str(unit) for unit in row) for row in self.grid))
            if self.retain_moves:
                self.movement = tuple(self.retain_moves)
                self.retain_moves.clear()
            else:
                self.grab_user_keys()
            for move in self.movement:
                self.process_movement(move)
                if self.reset_game or self.quit_game or move not in self.valid_moves:
                    break

            if self.reset_game or self.quit_game:
                break

        if self.quit_game:
            self.game_running = False

    # clears terminal to make space for next frame
    def clear_board(self) -> None:
        """Clear the terminal."""
        print("\033[H\033[2J", end="")

    def grab_user_keys(self) -> None:
        """Wait for user input and their move."""
        laro = tuple(self.laro_character.coordinates)
        ground_item = None
        if laro in self.axe_item.coordinates:
            ground_item = self.axe_item
        elif laro in self.flamethrower_item.coordinates:
            ground_item = self.flamethrower_item
        item_asset1 = ground_item.asset if ground_item else None
        item_asset2 = self.laro_character.current_item.asset if self.laro_character.current_item else None
        movement = input(f"""
W to move up
S to move down
D to move right
A to move left
Q to quit
! to reset level
P to pickup item

# of mushrooms: {self.laro_character.mushroom_score}

Item on the ground: {item_asset1}
Currently picked up item: {item_asset2}
Move: """).lower()

        self.movement = tuple(movement)

    # Processes movements given by the player to be validated using collision_check
    def process_movement(self, move: str) -> None:
        """Process the user's movement letter by letter and call the appropriate functions.

        Args:
            move (str): move of the player

        """
        if move == "q":
            self.quit_game = True
            return
        elif move == "!":
            to_retain = self.movement.index("!")
            self.reset_game = True
            self.retain_moves = self.movement[to_retain+1:]
            return
        elif move == "w":
            self.laro_character.number_of_moves += 1
            self.collision_check(-1, 0)
        elif move == "s":
            self.laro_character.number_of_moves += 1
            self.collision_check(1, 0)
        elif move == "a":
            self.laro_character.number_of_moves += 1
            self.collision_check(0, -1)
        elif move == "d":
            self.laro_character.number_of_moves += 1
            self.collision_check(0, 1)
        elif move == "p":
            self.handle_pickup()

        if len(self.mushroom_object.coordinates) == 0:  # win check
            self.clear_board()
            self.grid[self.laro_character.coordinates[0]][self.laro_character.coordinates[1]] = self.laro_character
            print("\n".join("".join(str(unit) for unit in row) for row in self.grid))
            self.game_win()
            self.reset_game = True
            return

        self.grid[self.laro_character.coordinates[0]][self.laro_character.coordinates[1]] = self.laro_character
        ascii_grid = self.grid_to_ascii()
        if self.args.output is not None:
            write_output(self.args.output, ascii_grid, self.rows, self.columns, game_win=False)

    # Para sa display ng "Current Item: "
    def handle_pickup(self) -> None:
        """User pickup logic for items."""
        i, j = self.laro_character.coordinates
        # If Laro is in Axe.
        if not self.laro_character.current_item and (i, j) in self.axe_item.coordinates:
            self.laro_character.current_item = self.axe_item
            self.axe_item.coordinates.discard((i, j))
            self.grid[i][j] = self.open_tile
        # If Laro is in Flamethrower
        elif not self.laro_character.current_item and (i, j) in self.flamethrower_item.coordinates:
            self.laro_character.current_item = self.flamethrower_item
            self.flamethrower_item.coordinates.discard((i, j))
            self.grid[i][j] = self.open_tile

    def collision_check(self, direction_i: int, direction_j: int) -> None:
        """Check if the user move was valid or invalid and call the function for an interaction.

        Args:
            direction_i (int): Change of position in the vertical direction
            direction_j (int): Change of position in the horizontal direction

        """
        # This part prevents the character from exiting the grid borders
        if not (0 <= self.laro_character.coordinates[0] + direction_i < self.rows
            and 0 <= self.laro_character.coordinates[1] + direction_j < self.columns):
            return

        new_coordinate = \
        self.grid[self.laro_character.coordinates[0] + direction_i][self.laro_character.coordinates[1] + direction_j]
        if isinstance(new_coordinate, Tiles):
            if new_coordinate.is_deadly:
                self.clear_board()
                self.flip_screen_ui()
                print("\n".join("".join(str(unit) for unit in row) for row in self.grid))
                self.game_over()
            else:
                self.flip_screen_ui()
                self.laro_character.coordinates[0] += direction_i
                self.laro_character.coordinates[1] += direction_j
        elif isinstance(new_coordinate, Objects):
            # For Rocks
            if new_coordinate.is_movable:
                self.flip_screen_ui()
                self.handle_rock_collision(direction_i, direction_j)
                # For Mushrooms
            elif new_coordinate.is_collectible:
                mushroom_i = self.laro_character.coordinates[0] + direction_i
                mushroom_j = self.laro_character.coordinates[1] + direction_j
                self.mushroom_object.coordinates.discard((mushroom_i, mushroom_j))
                self.grid[mushroom_i][mushroom_j] = self.open_tile
                self.laro_character.mushroom_score += 1
                self.flip_screen_ui()
                self.laro_character.coordinates[0] += direction_i
                self.laro_character.coordinates[1] += direction_j
            # For Trees
            elif new_coordinate.name == "tree":
                self.handle_tree_interaction(direction_i, direction_j)
                self.flip_screen_ui()
        else:
            self.flip_screen_ui()
            self.laro_character.coordinates[0] += direction_i
            self.laro_character.coordinates[1] += direction_j

    # Runs upon moving towards a rock
    def handle_rock_collision(self, direction_i: int, direction_j: int) -> None:
        """Check if a rock can be pushed by the user. Also handles rock and water interaction.

        Args:
            direction_i (int): Change of position in the vertical direction
            direction_j (int): Change of position in the horizontal direction

        """
        # This is for the coordinates of the tile behind the rock
        rock_i = self.laro_character.coordinates[0] + direction_i
        rock_j = self.laro_character.coordinates[1] + direction_j
        behind_i = rock_i + direction_i
        behind_j = rock_j + direction_j
        # This checks if the tile behind the rock is within the map.
        if 0 <= behind_i < self.rows and 0 <= behind_j < self.columns \
            and isinstance(self.grid[behind_i][behind_j], Tiles):
            tile_behind = self.grid[behind_i][behind_j]
            if tile_behind.is_deadly:
                self.grid[behind_i][behind_j] = self.world_objects['_']
                self.grid[rock_i][rock_j] = self.world_objects['.']
                self.rock_object.coordinates.discard((rock_i, rock_j))
                self.water_tile.coordinates.discard((behind_i, behind_j))
                self.concrete_tile.coordinates.add((behind_i, behind_j))
                self.laro_character.coordinates[0] += direction_i
                self.laro_character.coordinates[1] += direction_j
            else:
                self.grid[behind_i][behind_j] = self.world_objects['R']
                self.rock_object.coordinates.discard((rock_i, rock_j))
                self.rock_object.coordinates.add((behind_i, behind_j))
                self.laro_character.coordinates[0] += direction_i
                self.laro_character.coordinates[1] += direction_j

    # Checks if an item is held and handles the proper interaction
    def handle_tree_interaction(self, direction_i: int, direction_j: int) -> None:
        """Check if a tree can be cut or burned down by the character.

        Args:
            direction_i (int): Change of position in the vertical direction
            direction_j (int): Change of position in the horizontal direction

        """
        tree_i = self.laro_character.coordinates[0] + direction_i
        tree_j = self.laro_character.coordinates[1] + direction_j
        if self.laro_character.current_item:
            if self.laro_character.current_item.name == "axe":
                self.flip_screen_ui()
                self.tree_object.coordinates.discard((tree_i, tree_j))
                self.grid[tree_i][tree_j] = self.open_tile
                self.laro_character.current_item = None
                self.laro_character.coordinates[0] += direction_i
                self.laro_character.coordinates[1] += direction_j
            elif self.laro_character.current_item.name == "flamethrower":
                self.flip_screen_ui()
                self.burn_connected_trees(tree_i, tree_j)
                self.laro_character.current_item = None
                self.laro_character.coordinates[0] += direction_i
                self.laro_character.coordinates[1] += direction_j

    # Pang-locate lang ng katabing puno
    def burn_connected_trees(self, start_i: int, start_j: int) -> None:
        """Collect all orthogonally adjacent trees to be burned by the flamethrower.

        Args:
            start_i (int): Starting tree position in the vertical direction
            start_j (int): Starting tree position in the horizontal direction

        """
        burned = set()
        stack = [(start_i, start_j)]
        while stack:
            i, j = stack.pop()
            if (i, j) in burned or (i, j) not in self.tree_object.coordinates:
                continue
            self.tree_object.coordinates.discard((i, j))
            self.grid[i][j] = self.open_tile
            burned.add((i, j))
            for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                ni, nj = i + di, j + dj
                if (ni, nj) in self.tree_object.coordinates:
                    stack.append((ni, nj))

    # Updates the position of Laro and reverts previous coordinate to it's previous state
    def flip_screen_ui(self) -> None:
        """Revert the cell grid the character was previously on to its state before the character stepped on it."""
        coordinate_found = False
        for keys, values in self.world_objects.items():
            if keys != "L" and tuple(self.laro_character.coordinates) in values.coordinates:
                self.grid[self.laro_character.coordinates[0]][self.laro_character.coordinates[1]] = values
                coordinate_found = True
        if not coordinate_found:
            self.grid[self.laro_character.coordinates[0]][self.laro_character.coordinates[1]] = self.world_objects["."]

    # For the "Game Over" display kapag natapakan si water
    def game_over(self) -> None:
        """Stop the game loop when the character steps on water.

        Raises:
            RestartGameError: Forces the core game engine loop to restart and initiate a new game.

        """
        print('\n GAME OVER! You drowned. \n')
        ascii_grid = self.grid_to_ascii()
        write_output('output.txt', ascii_grid, self.rows, self.columns, game_win=False)
        input("Press Enter to restart...")
        raise RestartGameError

    # For the "Game Win" display upon collecting all mushrooms
    def game_win(self) -> None:
        """Stop the game when the character has collected all mushrooms and insert their name into the leaderboard."""
        print('You WIN! You got all mushrooms!')
        ascii_grid = self.grid_to_ascii()
        write_output(self.args.output or 'output.txt', ascii_grid, self.rows, self.columns, game_win=True)

        if __name__ == "__main__":
            input('Press ENTER to restart!')
        else:
            while True:
                name_prompt = "Enter name for leaderboard, max 20 characters"
                name = input(name_prompt + f"(score: {self.laro_character.number_of_moves}): ")
                if len(name) <= 0 or len(name) > 20:
                    print("ERROR: Invalid name")
                else:
                    break

            self.process_leaderboard(name)

            input('You have been added to the leaderboard! Press ENTER to restart!')

    def process_leaderboard(self, name: str) -> None:
        """Input the information about the player name and number of moves into the SQL database.

        Args:
            name (str): The name inputted by the user during the game won prompt

        """
        try:
            connection = db.get_connection('leaderboard/leaderboard.db')
        except sqlite3.OperationalError:
            connection = db.get_connection('ShroomRaider_Extension/leaderboard/leaderboard.db')
        cur = connection.cursor()
        try:
            db.create_level_leaderboard(connection, self.level[:-4])
            db.insert_user(connection, self.level[:-4], name, self.laro_character.number_of_moves)
            db.output_leaderboard(cur, self.level[:-4])
        finally:
            if connection:
                connection.close()

    # converts asset grid back into ascii grid
    def grid_to_ascii(self) -> list[list[str]]:
        """Convert the current grid to ASCII.

        Returns:
            list[list[str]]: Contains a version of the grid in ASCII

        """
        ascii_grid = []
        for i in range(self.rows):
            row = []
            row.extend((self.grid[i][j].ascii_str) for j in range(self.columns))
            ascii_grid.append(row)
        return ascii_grid


if __name__ == "__main__":
    GameEngine()
