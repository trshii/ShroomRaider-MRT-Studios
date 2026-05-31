class Tiles:
    def __init__(self, name: str, is_deadly: bool, coordinates: list, asset: str, ascii_str: str) -> None:
        self.name = name
        self.is_deadly = is_deadly
        self.coordinates = coordinates
        self.asset = asset
        self.ascii = ascii_str

    def __str__(self) -> str:
        return f"{self.asset}"

    def is_tile_deadly(self) -> bool:
        return self.is_deadly


class Objects:
    def __init__(self, name: str, is_movable: bool, is_collectible: bool, coordinates: list, asset: str, ascii_str: str) -> None:
        self.name = name
        self.is_movable = is_movable
        self.is_collectible = is_collectible
        self.coordinates = coordinates
        self.asset = asset
        self.ascii = ascii_str

    def __str__(self) -> str:
        return f"{self.asset}"

    def is_object_movable(self) -> bool:
        return self.is_movable

    def is_object_collectible(self) -> bool:
        return self.is_collectible


class Items:
    def __init__(self, name: str, coordinates: list, asset: str, ascii_str: str) -> None:
        self.name = name
        self.coordinates = coordinates
        self.asset = asset
        self.ascii = ascii_str

    def __str__(self) -> str:
        return f"{self.asset}"

    def item_type(self) -> str:
        return f"{self.name}"


class Character:
    def __init__(self, name: str, coordinates: list, asset: str, ascii_str: str) -> None:
        self.name = name
        self.coordinates = coordinates
        self.asset = asset
        self.ascii = ascii_str
        self.current_item = None
        self.mushroom_score = 0

    def __str__(self) -> str:
        return f"{self.asset}"
