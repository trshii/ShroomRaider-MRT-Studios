import os
import sys
from argparse import Namespace

try: #in cases that shroom_raider.py is ran outside of its directory
    from ShroomRaider_core.assets import assets_dict
    from ShroomRaider_core.classes import Character, Items, Objects, Tiles
    from ShroomRaider_core.parse import parse_args, parse_level, write_output
except ImportError:
    from assets import assets_dict
    from classes import Character, Items, Objects, Tiles
    from parse import parse_args, parse_level, write_output

args = Namespace(file=None, moves=None, output=None)


# Initialization of main game objects and variables
def game_initialization(level_data: dict, rows: int, columns: int, retain_moves: list) -> bool:
    # Getting assets
    asset = assets_dict()

    # Loading of class:Tiles
    open_tile: Tiles = Tiles("open", False, level_data.get('.', set()), asset["white_space"], '.')
    water_tile: Tiles = Tiles("water", True, level_data.get('~', set()), asset["water"], '~')
    concrete_tile: Tiles = Tiles("concrete", False, level_data.get('_', set()), asset["concrete"], '_')

    # Loading of class:Objects
    tree_object: Objects = Objects("tree", False, False, level_data.get('T', set()), asset["tree"], 'T')
    rock_object: Objects = Objects("rock", True, False, level_data.get('R', set()), asset["rock"], 'R')
    mushroom_object: Objects = Objects("mushroom", False, True, level_data.get('+', set()), asset["mushroom"], '+')

    # Loading of class:Items
    axe_item: Items = Items("axe", level_data.get('x', set()), asset["axe"], 'x')
    flamethrower_item: Items = Items("flamethrower", level_data.get('*', set()), asset["fire"], '*')

    # MC Starting position
    laro_character: Character = Character('laro', level_data.get('L', set()), asset['main_character'], 'L')

    # World Objects

    world_objects = {".": open_tile,
                     "~": water_tile,
                     "_": concrete_tile,
                     "T": tree_object,
                     "R": rock_object,
                     "+": mushroom_object,
                     "x": axe_item,
                     "*": flamethrower_item,
                     "L": laro_character}

    # Player Information
    for (i, j) in world_objects["L"].coordinates:
        laro_coordinates = [i, j]

    current_item = []
    score = 0

    # Making of open board
    grid = stage_initializer(rows, columns, world_objects)
    world_objects["L"].coordinates.clear()

    return game_engine(current_item, score, laro_coordinates, grid, world_objects, retain_moves, rows, columns)


# Starts the main grid out full of '.'
def stage_initializer(rows: int, columns: int, world_objects: dict) -> list:
    grid = [[world_objects["."] for _ in range(columns)] for _ in range(rows)]
    return stage_loader(grid, world_objects)


# Loads in the proper objects into the grid
def stage_loader(grid: list, world_objects: dict) -> list:
    for value in world_objects.values():
        for i, j in value.coordinates:
            grid[i][j] = value
    return grid


# Gathers user inputs from the terminal
def grab_user_keys(score: int, current_item: list, laro_coordinates: list, world_objects: dict) -> str:

    if args.moves:
        movement = list(args.moves)
        args.moves = None   # consume only once
        return movement

    # Pang-display agad ng item once ne tumapak siya doon.
    laro = tuple(laro_coordinates)
    ground_item = None
    if laro in world_objects["x"].coordinates:
        ground_item = "Axe"
    elif laro in world_objects["*"].coordinates:
        ground_item = "Flamethrower"
    item_asset1 = get_item_asset(ground_item, world_objects) if ground_item else None
    item_asset2 = get_item_asset(current_item[0], world_objects) if current_item else None
    movement = input(f"""
W to move up
S to move down
D to move right
A to move left
Q to quit
! to reset level
P to pickup item

# of mushrooms: {score}

Item on the ground: {item_asset1}
Currently picked up item: {item_asset2}
Move: """).lower()

    return list(movement)


# Processes movements given by the player to be validated using collision_check
def process_movement(movement: list, current_item: list, score: int, laro_coordinates: list, grid: list, world_objects: dict, rows: int, columns: int) -> tuple:
    for move in movement:
        if move == "q":
            return False, True, score, []
        elif move == "!":
            to_retain = movement.index("!")
            return True, False, score, movement[to_retain + 1:]
        elif move == "w":
            score = collision_check(-1, 0, current_item, score, laro_coordinates, grid, world_objects, rows, columns)
        elif move == "s":
            score = collision_check(1, 0, current_item, score, laro_coordinates, grid, world_objects, rows, columns)
        elif move == "a":
            score = collision_check(0, -1, current_item, score, laro_coordinates, grid, world_objects, rows, columns)
        elif move == "d":
            score = collision_check(0, 1, current_item, score, laro_coordinates, grid, world_objects, rows, columns)
        elif move == "p":
            handle_pickup(current_item, laro_coordinates, grid, world_objects)
        else:
            break

        if len(world_objects['+'].coordinates) == 0:  # win check
            clear_board()
            grid[laro_coordinates[0]][laro_coordinates[1]] = world_objects["L"]
            print("\n".join("".join(str(unit) for unit in row) for row in grid))
            game_win(grid, world_objects, rows, columns)
            return True, False, score, []

        grid[laro_coordinates[0]][laro_coordinates[1]] = world_objects["L"]
        ascii_grid = grid_to_ascii(grid, world_objects)
        if args.output is not None:
            write_output(args.output, ascii_grid, False, rows, columns)

    return False, False, score, []


# For the "Game Over" display kapag natapakan si water
def game_over(grid: list, world_objects: dict, rows: int, columns: int) -> None:
    print('\n GAME OVER! You drowned. \n')
    ascii_grid = grid_to_ascii(grid, world_objects)
    write_output('output.txt', ascii_grid, False, rows, columns)
    input("Press Enter to restart...")
    raise Exception("RESTART")


# For the "Game Win" display upon collecting all mushrooms
def game_win(grid: list, world_objects: dict, rows: int, columns: int) -> None:
    print('You WIN! You got all mushrooms!')
    ascii_grid = grid_to_ascii(grid, world_objects)
    write_output(args.output or 'output.txt', ascii_grid, True, rows, columns)
    input('Press ENTER to restart!')


def collision_check(direction_i: int, direction_j: int, current_item: list, score: int, laro_coordinates: list, grid: list, world_objects: dict, rows: int, columns: int) -> int:
    # This part prevents the character from exiting them (kahit na meron siyang axe)
    if not (0 <= laro_coordinates[0] + direction_i < len(grid) and 0 <= laro_coordinates[1] + direction_j < len(grid[0])):
        return score

    new_coordinate = grid[laro_coordinates[0] + direction_i][laro_coordinates[1] + direction_j]
    if isinstance(new_coordinate, Tiles):
        if new_coordinate.is_tile_deadly():
            clear_board()
            grid[laro_coordinates[0]][laro_coordinates[1]] = world_objects["."]
            print("\n".join("".join(str(unit) for unit in row) for row in grid))
            game_over(grid, world_objects, rows, columns)
        else:
            flip_screen_ui(laro_coordinates, grid, world_objects)
            laro_coordinates[0] += direction_i
            laro_coordinates[1] += direction_j
    elif isinstance(new_coordinate, Objects):
        # For Rocks
        if new_coordinate.is_object_movable():
            flip_screen_ui(laro_coordinates, grid, world_objects)
            handle_rock_collision(direction_i, direction_j, laro_coordinates, grid, world_objects)
            # For Mushrooms
        elif new_coordinate.is_object_collectible():
            mushroom_i = laro_coordinates[0] + direction_i
            mushroom_j = laro_coordinates[1] + direction_j
            world_objects['+'].coordinates.discard((mushroom_i, mushroom_j))
            grid[mushroom_i][mushroom_j] = world_objects['.']
            score += 1
            flip_screen_ui(laro_coordinates, grid, world_objects)
            laro_coordinates[0] += direction_i
            laro_coordinates[1] += direction_j
        # For Trees
        elif new_coordinate.name == "tree":
            handle_tree_interaction(direction_i, direction_j, current_item, laro_coordinates, grid, world_objects)
            flip_screen_ui(laro_coordinates, grid, world_objects)
    else:
        flip_screen_ui(laro_coordinates, grid, world_objects)
        laro_coordinates[0] += direction_i
        laro_coordinates[1] += direction_j

    return score


# Runs upon moving towards a rock
def handle_rock_collision(direction_i: int, direction_j: int, laro_coordinates: list, grid: list, world_objects: dict) -> None:
    # This is for the coordinates of the tile behind the rock
    rock_i = laro_coordinates[0] + direction_i
    rock_j = laro_coordinates[1] + direction_j
    behind_i = rock_i + direction_i
    behind_j = rock_j + direction_j
    # This checks if the tile behind the rock is within the map.
    if 0 <= behind_i < len(grid) and 0 <= behind_j < len(grid[0]) and isinstance(grid[behind_i][behind_j], Tiles):
        tile_behind = grid[behind_i][behind_j]
        if tile_behind.is_tile_deadly():
            grid[behind_i][behind_j] = world_objects['_']
            grid[rock_i][rock_j] = world_objects['.']
            world_objects['R'].coordinates.discard((rock_i, rock_j))
            world_objects['~'].coordinates.discard((behind_i, behind_j))
            world_objects['_'].coordinates.add((behind_i, behind_j))
            laro_coordinates[0] += direction_i
            laro_coordinates[1] += direction_j
        else:
            grid[behind_i][behind_j] = world_objects['R']
            world_objects['R'].coordinates.discard((rock_i, rock_j))
            world_objects['R'].coordinates.add((behind_i, behind_j))
            laro_coordinates[0] += direction_i
            laro_coordinates[1] += direction_j


# Checks if an item is held and handles the proper interaction
def handle_tree_interaction(direction_i: int, direction_j: int, current_item: list, laro_coordinates: list, grid: list, world_objects: list) -> None:
    tree_i = laro_coordinates[0] + direction_i
    tree_j = laro_coordinates[1] + direction_j
    if current_item:
        if current_item[0] == "Axe":
            flip_screen_ui(laro_coordinates, grid, world_objects)
            world_objects["T"].coordinates.discard((tree_i, tree_j))
            grid[tree_i][tree_j] = world_objects["."]
            current_item.clear()
            laro_coordinates[0] += direction_i
            laro_coordinates[1] += direction_j
        elif current_item[0] == "Flamethrower":
            flip_screen_ui(laro_coordinates, grid, world_objects)
            burn_connected_trees(tree_i, tree_j, grid, world_objects)
            current_item.clear()
            laro_coordinates[0] += direction_i
            laro_coordinates[1] += direction_j


# Pang-locate lang ng katabing puno
def burn_connected_trees(start_i: int, start_j: int, grid: list, world_objects: dict) -> None:
    burned = set()
    stack = [(start_i, start_j)]
    while stack:
        i, j = stack.pop()
        if (i, j) in burned or (i, j) not in world_objects["T"].coordinates:
            continue
        world_objects["T"].coordinates.discard((i, j))
        grid[i][j] = world_objects["."]
        burned.add((i, j))
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ni, nj = i + di, j + dj
            if (ni, nj) in world_objects["T"].coordinates:
                stack.append((ni, nj))


# Gets the asset of an item to be displayed on the main UI
def get_item_asset(item_name: str, world_objects: dict):
    if item_name == "Axe":
        return world_objects["x"].asset   # tileset or icon
    elif item_name == "Flamethrower":
        return world_objects["*"].asset
    return None


# Para sa display ng "Current Item: ". Yung sa "on the ground: " display, sa grab_users_key na lang kasi nagbu-bug dito haha
def handle_pickup(current_item: list, laro_coordinates: list, grid: list, world_objects: dict) -> None:
    i, j = laro_coordinates
    # If Laro is in Axe.
    if (i, j) in world_objects["x"].coordinates:
        if not current_item:
            current_item.append("Axe")
            world_objects["x"].coordinates.discard((i, j))
            grid[i][j] = world_objects['.']
    # If Laro is in Flamethrower
    elif (i, j) in world_objects["*"].coordinates:
        if not current_item:
            current_item.append("Flamethrower")
            world_objects["*"].coordinates.discard((i, j))
            grid[i][j] = world_objects['.']


# Updates the position of Laro and reverts previous coordinate to it's previous state
def flip_screen_ui(laro_coordinates: list, grid: list, world_objects: dict) -> None:
    coordinate_found = False
    for values in world_objects.values():
        if tuple(laro_coordinates) in values.coordinates:
            grid[laro_coordinates[0]][laro_coordinates[1]] = values
            coordinate_found = True
    if not coordinate_found:
        grid[laro_coordinates[0]][laro_coordinates[1]] = world_objects["."]


# converts asset grid back into ascii grid
def grid_to_ascii(grid: list, world_objects: dict) -> list:
    reverse_map = {obj: ascii_char for ascii_char, obj in world_objects.items()}
    len_x, len_y = len(grid[0]), len(grid)

    ascii_grid = []

    for i in range(len_y):
        row = []
        for j in range(len_x):
            obj = grid[i][j]
            ascii_char = reverse_map[obj]
            row.append(ascii_char)
        ascii_grid.append(row)

    return ascii_grid


# clears terminal to make space for next frame
def clear_board():
    if sys.platform.startswith("win"):
        os.system("cls")
    else:
        os.system("clear")


def game_engine(current_item: list, score: int, laro_coordinates: list, grid: list, world_objects: dict, retain_moves: list, rows: int, columns: int) -> tuple:
    while True:
        clear_board()
        print("\n".join("".join(str(unit) for unit in row) for row in grid))
        if retain_moves:
            reset_game, quit_game, score, retain_moves = process_movement(retain_moves, current_item, score, laro_coordinates, grid, world_objects, rows, columns)
        else:
            movement = grab_user_keys(score, current_item, laro_coordinates, world_objects)
            reset_game, quit_game, score, retain_moves = process_movement(movement, current_item, score, laro_coordinates, grid, world_objects, rows, columns)

        if reset_game or quit_game:
            break

    if quit_game:
        return False, []
    if reset_game:
        return True, retain_moves


def game_start() -> None:
    game_running = True
    retain_moves = []
    while game_running:
        try:
            level_data = parse_level(args.file or 'level4.txt')
            rows, columns = level_data.pop("rows"), level_data.pop("cols")
            game_running, retain_moves = game_initialization(level_data, rows, columns, retain_moves)
        except Exception as e:
            if str(e) == "RESTART":
                continue
            raise


if __name__ == "__main__":
    args = parse_args()
    game_start()
