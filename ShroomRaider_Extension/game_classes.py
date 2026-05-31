from dataclasses import dataclass


@dataclass
class Tiles:
    """A class to represent in-game Tiles.

    Attributes
    ----------
    name : str
        name of the tile.
    asset : str
        asset to be used when the tile is printed in the terminal.
    ascii_str : str
        string to be used when writing the output in the .txt file.
    coordinates : set[tuple]
        contains the coordinates in i, j format of the tiles in the grid.
    is_deadly : bool
        determines if the game will end if the player steps on this tile.

    Methods
    -------
    __str__(self):
        prints the tile's asset.

    """

    name: str
    asset: str
    ascii_str: str
    coordinates: set[tuple]
    is_deadly: bool

    def __str__(self) -> str:
        """Return the asset of the tile.

        Returns:
            str: asset of the tile

        """
        return f"{self.asset}"


@dataclass
class Objects:
    """A class to represent in-game Objects.

    Attributes
    ----------
    name : str
        name of the object.
    asset : str
        asset to be used when the object is printed in the terminal.
    ascii_str : str
        string to be used when writing the output in the .txt file.
    coordinates : set[tuple]
        contains the coordinates in i, j format of the objects in the grid.
    is_movable : bool
        determines if the player can move this object when they walk into a space the object is in.
    is_collectible : bool
        determines if the player can collect this object.

    Methods
    -------
    __str__(self):
        prints the object's asset.

    """

    name: str
    asset: str
    ascii_str: str
    coordinates: set[tuple]
    is_movable: bool
    is_collectible: bool

    def __str__(self) -> str:
        """Return the asset of the object.

        Returns:
            str: asset of the object

        """
        return f"{self.asset}"


@dataclass
class Items:
    """A class to represent in-game Items.

    Attributes
    ----------
    name : str
        name of the item.
    asset : str
        asset to be used when the item is printed in the terminal.
    ascii_str : str
        string to be used when writing the output in the .txt file.
    coordinates : set[tuple]
        contains the coordinates in i, j format of the items in the grid.

    Methods
    -------
    __str__(self):
        prints the item's asset.

    """

    name: str
    asset: str
    ascii_str: str
    coordinates: set[tuple]

    def __str__(self) -> str:
        """Return the asset of the item.

        Returns:
            str: asset of the item

        """
        return f"{self.asset}"


@dataclass
class Character:
    """A class to represent the player character.

    Attributes
    ----------
    name : str
        name of the character.
    asset : str
        asset to be used when the character is printed in the terminal.
    ascii_str : str
        string to be used when writing the output in the .txt file.
    coordinates : list[int, int]
        contains the coordinates of the player character in i, j format.
    mushroom_score : int
        contains how many mushrooms the player has collected
    number_of_moves : int
        contains how many moves the player has made
    current_item : Items
        contains what the player is currently holding. None if no items.

    Methods
    -------
    __str__(self):
        prints the character's asset.

    """

    name: str
    asset: str
    ascii_str: str
    coordinates: list[int, int]
    mushroom_score: int
    number_of_moves: int
    current_item: Items

    def __str__(self) -> str:
        """Return the asset of the character.

        Returns:
            str: asset of the character

        """
        return f"{self.asset}"


class RestartGameError(Exception):
    """Exception raised when the game is restarted."""
