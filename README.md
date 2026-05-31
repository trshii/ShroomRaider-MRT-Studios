[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/l5DU_0yz)

# 🍄 **SHROOM RAIDER: *A Fun Terminal-Based Adventure Puzzle Game*** 🌲

### **📘 Course / Subject: *CS 11 - Computer Programming I***
### **👨‍💻 Submitted by: *MRT Studios***
- **Radius Vector Lapitan**  
    I - BS Computer Science, FIJ/MUV3
- **Treixee Dominic Cruz**  
    I - BS Computer Science, WIJ/MQR2
- **Mark Stephen Beloro**  
    I - BS Computer Science, FIJ/MUV1
### **📆 Date Submitted: *November 14, 2025***


## **1. Game Introduction**
**Shroom Raider** is a simple yet challenging grid-based game where a player explores forest-like levels, collecting mushrooms, avoiding dangerous tiles, and using items to overcome obstacles. The goal of this game is to collect all the mushrooms without falling into the deadly tiles, such as water, while managing the limited resources or items that are provided around the map. This game is built using Python, incorporating:
- **Object-Oriented Programming** for using classes,
- **File Handling** for loading different levels,
- **2D Grid Manipulation** for creating the forest maps,
- **Movement and Collision Algorithms** for the player movements,
- **Inventory Systems** for the item collecting logic, and
- **Recursion** for the burning of connected trees.



## **2. User Manual**

### **2.1. System Requirements**
- Python 3.13+

### **2.2. How to Run the Game**
1. Open your computer terminal.
2. If you have not installed Python yet, run this:
    ```markdown
    python3 -m pip install
    ```
3. To make sure that Python3 and pip are installed, run this:
    ```markdown
    python3 --version
    pip3 --version
    ```
3. After installing, navigate into the game folder.
    - You can open your File Explorer on your computer, navigate into the game folder, and copy the file location in the address bar at the top. 
    - After that, paste the location in the ```<File Location>```.
        ```markdown
        cd "<File location>"
        ```
3. Run the game.
    ```markdown
    python Shroom_Raider.py
    ```

### **2.3. Controls**
| Key | Action |  
| :---: | :---: |
| W | Move up |
| A | Move left |
| S | Move down |
| D | Move right |
| P | Pick up item |
| ! | Reset current level |
| Q | Quit game immediately |  

**NOTE:** Inputs are case-insensitive.

### **2.4. Game Objectives**
- Collect all mushrooms.
- Avoid the water.
- Avoid getting trapped.
- Use the items strategically.

### **2.5. Game Objects**
| UI| ASCII | Object |  
| :---: | :---: | :---: |
| 👦 | L | Player / Laro |
| 🍄 | + | Mushroom |
| 🪨 | R | Rock |
| 🌲 | T | Tree |
| 🪓 | x | Axe |
| 🔥 | * | Flamethrower |
| Whitespace | . | Ground | 
| 🟦 | ~ | Water | 
| ⬜ | _ | Concrete / Paved Tile |



## **3. Code Organization / Folder Structure**
```folder_structure
/Shroom_Raider_core
 ├── __pycache__
 │    ├── Shroom_Raider.cpython-313.pyc
 │    ├── __init__.cpython-313.pyc
 │    ├── assets.cpython-313.pyc
 │    ├── classes.cpython-313.pyc
 │    └── parse.cpython-313.pyc
 ├── levels
 │    ├── BIG_TEST.txt
 │    ├── level1.txt
 │    ├── level2.txt
 │    ├── level3.txt
 │    └── level4.txt
 ├── pytest
 │    ├── __pycache__
 │    │    ├── __init__.cpython-313.pyc
 │    │    ├── test_Shroom_Raider.cpython-313-pytest-8.4.2.pyc
 │    │    ├── test_assets.cpython-313-pytest-8.4.2.pyc
 │    │    └── test_classes.cpython-313-pytest-8.4.2.pyc
 │    ├── __init__.py
 │    ├── test_Shroom_Raider.py
 │    ├── test_assets.py
 │    └── test_classes.py
 ├── Shroom_Raider.py
 ├── __init__.py
 ├── assets.py
 ├── classes.py
 ├── output.txt
 └── parse.py
```

## **4. How the Algorithm Works**

### **4.1. Grid Loading**
1. Each forest map is located in a text file.
2. All blocks in the map are represented by ASCII characters.
3. Each level file is read line-by-line.
4. Each block in the map is converted into class objects.
5. The objects are stored in a list grid.

### **4.2. Movement Algorithm and Object Interaction**
1. Each character in the player input is read.
2. Laro's new coordinate is computed.
3. Collision Check:  
    - **Outside of the Map or Out-of-Bounds**
        - *If Laro tries to move to a coordinate that has an index of less than 0 or an index that is greater than the last row or column index of the grid, the game cancels that movement.*
    - **Water**
        - *If Laro moves to a coordinate that has '~' in it or a water tile, the player immediately loses the game since a water tile is considered deadly (is_deadly = True).*
            ```water_tile
            water_tile: Tiles = Tiles("water", True, level_data.get('~', set()), asset["water"], '~')
            ```
    - **Rock**
        - *If Laro moves to a coordinate that has 'R' or a rock object in it, and the tile behind that rock is empty, Laro moves to that coordinate and the rock moves to that empty tile behind it since a rock object is considered movable but not collectible (is_movable = True, is_collectible = False).*
            ```rock_object
            rock_object: Objects = Objects("rock", True, False, level_data.get('R', set()), asset["rock"], 'R')
            ```
        - *If Laro moves to a coordinate that has 'R' or a rock object in it, and the tile behind that rock is occupied, the game cancels that movement.*
        - *If Laro moves to a coordinate that has 'R' or a rock object in it, and the tile behind that rock is '~' or a water tile; Laro moves to that coordinate, the rock disappears, and the water tile turns into a concrete tile or '_'.*
    - **Tree**
        - *If Laro moves to a coordinate that has 'T' or a tree object in it without an axe in its inventory, the game cancels that movement since a tree object is not movable nor collectible (is_movable = False, is_collectible = False).*
            ```tree_object
            tree_object: Objects = Objects("tree", False, False, level_data.get('T', set()), asset["tree"], 'T')
            ```
        - *If Laro moves to a coordinate that has 'T' or a tree object in it while holding an axe or 'x', Laro moves to that coordinate and the tree disappears.*
        - *If Laro moves to a coordinate that has 'T' or a tree object in it while holding a flamethrower or '\*', Laro moves to that coordinate, and the tree cluster that is connected to that tree disappears using DFS.*
    - **Mushroom**
        - *If Laro moves to a coordinate that has '+' or a mushroom object in it, Laro moves to that coordinate, the mushroom disappears, and the score increases by one since a mushroom object is considered collectible but not movable (is_movable = False, is_collectible = True).*
            ```mushroom_object
            mushroom_object: Objects = Objects("mushroom", False, True, level_data.get('+', set()), asset["mushroom"], '+')
            ```
4. The whole grid and the character coordinates are updated.

### **4.3. Win and Lose Conditions**
1. **Winning Condition:** 
    - All mushrooms in the map are collected and no mushrooms were left.  
        ```all_mushrooms_collected
        len(world_objects['+'].coordinates) == 0
        ```
    - This will trigger a UI message:
        ```win_ui_message
        You WIN! Goojab Lil Bro
        ```
2. **Losing Condition:** 
    - Laro steps on a water tile.
    - This will trigger a UI message:
        ```lose_ui_message
        GAME OVER! You drowned.
        ```
3. **Both conditions will then trigger this UI message:**
    ```restart
    Press ENTER to restart...
    ```

### **4.4. Quit and Reset System**

1. **Quit System**
    - ```Q``` will end the game immediately.
    - ```Q``` returns this tuple.
        ```reset
        for move in movement:
            if move == "q":
                return False, True, score, []
        ```
2. **Reset System**
    - ```!``` will reset the current level and will continue the moves after ```!```.
    - ```!``` returns this tuple.
        ```reset
        for move in movement:
            ...
            elif move == "!":
                to_retain = movement.index("!")
                return True, False, score, movement[to_retain + 1:]
        ```

## **5. Unit Tests**

### **5.1. Running Tests**
1. Open your computer terminal.
2. Navigate into the game folder.
    - You can open your File Explorer on your computer, navigate into the game folder, and copy the file location in the address bar at the top. 
    - After that, paste the location in the ```<File Location>```.
        ```markdown
        cd "<File location>"
        ```
3. Run the game.
    ```markdown
    pytest -v
    ```

### **5.2. Running Tests**
| File | Responsibility |
| :---: | :---: |
| ```test_Shroom_Raider.py``` | Movement, win/lose, reset, collisions |
| ```test_classes.py``` | Classes, object behavior, items |
| ```test_assets.py``` | Emoji and symbol mapping validity |

### **5.3. What the Tests Cover**
- **Level Loading Correctness**
    - Covered by functions in ```test_Shroom_Raider.py```: 
        - ```test_stage_initializer_and_loader```
        - ```test_stage_initializer_creates_correct_grid```
        - ```test_stage_loader_places_objects_correctly```
- **Grid Conversion to ASCII**
    - Covered by functions in ```test_Shroom_Raider.py```:
        - ```test_grid_to_ascii```
- **Item Pickup Rules**
    - Covered by functions in ```test_Shroom_Raider.py```:
        - ```test_pickup_adds_item_to_inventory```
    - Covered by functions in ```test_classes.py``` for item behavior validation:
        - ```test_item_pickup_success```
        - ```test_item_pickup_failure_holding_axe```
        - ```test_item_pickup_failure_holding_flamethrower```
- **Rock Pushing Mechanics**
    - Covered by functions in ```test_classes.py```:
        - ```test_rock_push_to_empty_tile```
        - ```test_rock_push_to_water```
        - ```test_rock_push_failure_to_immovable_obstacle```
        - ```test_rock_push_failure_to_another_rock```
- **Axe and Flamethrower Usage**
    - Covered by functions in ```test_classes.py```:
        - ```test_axe_use_success```
        - ```test_axe_use_failure```
        - ```test_flamethrower_use_success```
        - ```test_flamethrower_use_failure```
- **Burning Connected Trees (DFS)**
    - Covered by functions in ```test_Shroom_Raider.py```:
        - ```test_burn_connected_trees_removes_all_adjacent_trees```
- **Win Condition Logic**
    - Covered by functions in ```test_classes.py```:
        - ```test_win_condition```
    - Covered by functions in ```test_Shroom_Raider.py``` for validation:
        - ```test_game_win_output```
- **Lose Condition Logic**
    - Covered by functions in ```test_classes.py```:
        - ```test_lose_condition```
- **Reset Command**
    - Covered by functions in ```test_Shroom_Raider.py```:
        - ```test_reset_command_behavior```
- **Collision Boundaries**
    - Covered by functions in ```test_Shroom_Raider.py```:
        - ```test_collision_stops_at_map_edge```
- **Case-insensitive Input**
    - Covered by functions in ```test_Shroom_Raider.py```:
        - ```test_input_case_insensitive```
- **Inventory Restrictions**
    - Covered by functions in ```test_classes.py```:
        - ```test_character_initial_item_state```
        - ```test_item_pickup_failure_holding_axe```
        - ```test_item_pickup_failure_holding_flamethrower```
- **Mushroom Scoring (Single and Multiple)**
    - Covered by functions in ```test_classes.py```:
        - ```test_mushroom_collection_updates_scores```
        - ```test_mushroom_collection_updates_score_multiple```

### **5.4. Why These Tests are Reasonably Thorough**
- **These unit tests cover every major mechanic.**
- ***Edge cases* are unusual scenarios of what the program can handle, which may cause bugs if not tested. These are some of the edge cases that are included to avoid bugs:**
    - Movement into walls or outside the map
    - Pushing into water,
    - Pushing into rock,
    - Pushing into immovable objects,
    - Collecting multiple items,
    - Reset command in the middle of a movement sequence
    - Empty Inventory, and
    - Mixed cases inputs
    - Using tools incorrectly
- **All unit tests are pure functions and are isolated from UI.**
- **52 TOTAL TESTS, ALL PASSING**

---

# **REFERENCES**
## **ChatGPT Prompts**

**Prompt 1:**  
- What are classes in python?  

**Response 1:**  
Classes in Python exist to help you organize code in a clear, reusable, and scalable way.
They allow you to bundle data and functions that operate on that data into one structure.
Here’s a simple explanation of why classes exist:

1. To Model Real-World Things
Classes let you represent real-world objects.
Example:
A Dog has:  
data → name, age  
behaviors → bark(), eat()  
Instead of keeping these separate, a class groups them together.  
2. To Avoid Repeating Code (Reusability)  
You can create multiple objects from one class with the same structure.  
dog1 = Dog("Bruno", 3)  
dog2 = Dog("Max", 2)  
You write the code for the class once, and reuse it anytime you want.  
3. To Keep Code Organized  
Without classes, large projects become messy.  
Classes let you group:  
variables (called attributes)  
functions (called methods)  
This makes the program easier to read and maintain.  
4. To Use Object-Oriented Programming (OOP)  
Python supports OOP, a programming style used in most large software and applications.  
OOP is based on 4 pillars:  
Encapsulation – bundling data + methods  
Abstraction – hiding unnecessary complexity  
Inheritance – reusing features of existing classes  
Polymorphism – using the same method name for different behaviors  
This makes large-scale development manageable.  
5. To Create Custom Data Types  
Python has built-in types (int, list, dict).  
Classes let you create your own types.  
Example:  
class Student:  
    pass  
Now you have your own type called Student.  

---

**Prompt 2:**  
- What are these: __init__ and __str__?  

**Response 2:**  
__init__ and __str__ are special methods in Python classes—also called dunder methods (short for double underscore).  
They give your class special behaviors.  
Let’s break them down simply:  
1. __init__  
👉 The initializer (runs when you create an object)  
Think of __init__ as the constructor or the setup function for your object.  
It runs automatically every time you create an instance of a class.  
Example:  
class Student:  
    def __init__(self, name, age):  
        self.name = name  
        self.age = age  
s = Student("Ana", 17)  
What happens?  
__init__ sets the data of the object  
self.name = name stores the student’s name  
self.age = age stores the student’s age  
Purpose:  
✔ Initialize attributes  
✔ Prepare the object  
✔ Ensure the object starts with proper values  
2. __str__  
👉 Defines what the object looks like when you print it  
When you do:  
print(s)  
Python normally shows something ugly like:  
<__main__.Student object at 0x000001>  
But if you add __str__, you control the output:  
class Student:  
    def __init__(self, name, age):  
        self.name = name  
        self.age = age   
    def __str__(self):  
        return f"{self.name} is {self.age} years old."  
Now:  
print(s)  
shows:  
Ana is 17 years old.  
Purpose:  
✔ Makes printed objects readable  
✔ Controls human-friendly output  
✔ Useful for debugging and displaying data   

---

**Prompt 3:**  
- What is this function? isinstance()?  

**Response 3:**  
isinstance() is a built-in Python function used to check if a value (object) belongs to a specific type or class.  
- What isinstance() Does  
It answers the question:  
“Is this object an instance of this class or type?”  
Syntax:  
isinstance(object, class_or_type)  
It returns:  
True → if the object belongs to that type/class  
False → if not  
- Example 1 — Checking basic types  
x = 10  
print(isinstance(x, int))   # True  
print(isinstance(x, float)) # False  
- Example 2 — Checking lists, strings, etc.  
print(isinstance("Hello", str))   # True  
print(isinstance([1, 2, 3], list)) # True  
print(isinstance(3.14, int))       # False  
- Example 3 — Using it with classes  
class Student:  
    pass  
s = Student()  
print(isinstance(s, Student))   # True  
- Example 4 — Checking multiple possible types  
You can check several types at once using a tuple:  
x = 5.5  
print(isinstance(x, (int, float)))  # True  
This means: “Is x an int or a float?”  
- Why isinstance() is important  
It helps you:  
validate input  
avoid errors  
write safer and more flexible code  
check if an object is the correct type before using it  
- Quick analogy
Think of isinstance() like asking:  
“Is this ID card from this school?”   
If yes → True  
If no → False  

---

**Prompt 4:**  
- What is pytest module? 

**Response 4:**  
pytest is a popular Python testing framework used to write and run automated tests for your code.  
It makes testing: simple, readable, powerful.  
Developers use pytest to check if their programs work correctly.  
- Why pytest is used  
It's easy to write tests  
Tests look like normal Python functions  
It gives clear error messages  
It supports fixtures, parameterized tests, and plugins  
It's great for both beginners and professional projects  
- A simple pytest example  
1️⃣ Create a file named test_math.py  
def add(a, b):  
    return a + b  
def test_add():  
    assert add(2, 3) == 5  
2️⃣ Run pytest in the terminal:  
pytest  
Pytest will automatically find any file starting with test_  
and run all functions starting with test_.  
If the test passes:  
1 passed in 0.01s  
If it fails, pytest shows exactly where and why it failed.  
- What pytest gives you  
✔ Easy assertions  
You simply write:  
assert x == 5  
No need for special methods like in unittest.  
- Automatic test discovery  
Any file named:  
test_*.py, or  
*_test.py  
is automatically detected.  
- Fixtures  
Reusable resources for testing.  
Example:  
import pytest  
@pytest.fixture  
def sample():  
    return [1, 2, 3]  
def test_length(sample):  
    assert len(sample) == 3  
- Parameterized tests  
Testing multiple inputs easily:  
import pytest  
@pytest.mark.parametrize("a,b,result", [  
    (1, 2, 3),  
    (4, 5, 9),  
    (-1, 1, 0)  
])  
def test_add(a, b, result):  
    assert a + b == result  

In short:  
pytest is a tool that helps you automatically test your Python code to make sure everything works as expected.  

---

**Prompt 5:**  
- What are .fixture and .parametrize in pytest?

**Response 5:**  
In pytest, .fixture and .parametrize are decorators—special commands that add extra behavior to your test functions.  
Let’s break them down in the simplest way possible:  
1. @pytest.fixture  
👉 A fixture provides reusable data or setup for your tests.  
Think of a fixture as:  
“A function that prepares something your tests need.”  
Examples of what a fixture can provide:  
test data  
database connections  
sample objects  
setup steps (like opening files)  
✔ Example:  
import pytest  
@pytest.fixture  
def sample_list():  
    return [1, 2, 3]  
def test_length(sample_list):  
    assert len(sample_list) == 3  
How it works:  
sample_list() runs before the test  
The result of sample_list() is passed to test_length  
You can reuse the same fixture in multiple tests  
Purpose of fixtures: Avoid repeating setup code, Make tests cleaner, Share data across tests  
2. @pytest.mark.parametrize  
👉 Used to test multiple input values without writing many test functions.  
This decorator lets you run the same test with different sets of data.  
✔ Example:  
import pytest  
@pytest.mark.parametrize("a,b,result", [  
    (1, 2, 3),  
    (5, 5, 10),  
    (-1, 1, 0)  
])  
def test_add(a, b, result):  
    assert a + b == result  
How it works:  
pytest runs test_add three times  
Each time it uses a different set of values  
You avoid writing three different test functions  
Purpose of parametrize:  
Test many cases quickly  
Reduce duplicated code  
Make tests more complete and thorough  

---

**Prompt 6:**  
- What is os module in python?

**Response 6:**  
The os module in Python is a built-in module that lets your program interact with the operating system (Windows, macOS, or Linux).  
It provides tools to work with: files and folders, paths, environment variables, system information, running commands.  
You can think of it as Python’s way to “talk to” your computer.  
- What the os module is used for  
    1. Working with files and directories  
        Examples:  
        import os  
        os.mkdir("new_folder")         # make a new folder  
        os.listdir()                   # list files in the current directory  
        os.remove("file.txt")          # delete a file  
        os.rename("old.txt", "new.txt")  # rename a file  
    2. Working with file paths  
        To join paths safely across different systems:  
        os.path.join("folder", "file.txt")  
        To check if a file exists:  
        os.path.exists("data.csv")  
    3. Getting the current working directory
        os.getcwd()
        To change directories:
        os.chdir("C:/Users")
    4. Environment variables
        For example, reading your system’s PATH:
        os.environ["PATH"]
    5. Running system commands  
        os.system("echo Hello")  
        os.system("dir")   # Windows  
        os.system("ls")    # Mac/Linux 
- Why it's important
    - Used heavily in automation scripts
    - Helps with file management
    - Useful in web servers and backend development
    - Essential for data science file handling
    - Common in deployment and system tasks

---

**Prompt 7:**  
- What is argparse?

**Response 7:**  
argparse is a built-in Python module used to create command-line interfaces (CLI)—programs that you run in the terminal with arguments (like python script.py --name Ana --age 18).  
It helps you:  
read arguments from the command line  
validate them   
give automatic help messages  
make your programs more user-friendly  
Think of argparse as a tool that makes your Python script behave like real command-line tools.   

- Why argparse is useful?  
Without it, you would need to manually use sys.argv and parse strings yourself.  
argparse makes this easy and clean.  
- Simple Example  
👉 script: greet.py  
import argparse  
parser = argparse.ArgumentParser()  
parser.add_argument("--name", required=True)  
parser.add_argument("--age", type=int)  
args = parser.parse_args()  
print(f"Hello, {args.name}! You are {args.age} years old.")  
Run it in terminal:  
python greet.py --name Ana --age 17  
Output:  
Hello, Ana! You are 17 years old.  
- Key Features  
    1. Flags / Options  
        Example:  
        --name Ana  
        --age 17  
        You define these with add_argument.  
    2. Automatic help message  
        If you run:  
        python greet.py --help  
        Python prints a help menu automatically:  
        usage: greet.py [-h] --name NAME [--age AGE]  
        optional arguments:  
        -h, --help    show this help message and exit  
        --name NAME  
        --age AGE  
        You get this for free—no extra coding needed.  
    3. Type conversion  
        You can force arguments to be integers, floats, etc.  
        parser.add_argument("--count", type=int)  
    4. Default values  
        If the user doesn’t give a value:  
        parser.add_argument("--level", default="easy")  
    5. Positional arguments (no flag)  
        Example:  
        parser.add_argument("filename")  
        Run as:  
        python script.py data.txt  

---

**Prompt 8:**  
- What is namespace from argparse?  

**Response 8:**  
In argparse, a Namespace is simply an object that stores the values of the command-line arguments after parsing.  
When you run:  
args = parser.parse_args()  
args becomes an object of type argparse.Namespace.  
- What is a Namespace?  
A Namespace is like a small container that holds attributes.  
Example output:  
Namespace(name='Ana', age=17)  
You can think of it like a simple class instance where each argument becomes a variable.  
- Example  
Script:  
import argparse  
parser = argparse.ArgumentParser()  
parser.add_argument("--name")  
parser.add_argument("--age", type=int)  
args = parser.parse_args()  
print(args)  
print(args.name)  
print(args.age)  
Terminal:  
python script.py --name Ana --age 17  
Output:  
Namespace(name='Ana', age=17)  
Ana  
17  
- Why a Namespace?  
It makes the parsed arguments easy to use.  
Instead of:  
args["name"]  
like a dictionary, you write:  
args.name  
Cleaner and more readable.  
- Can you convert a Namespace to a dictionary?  
Yes:  
vars(args)  
Example:  
print(vars(args))  
{'name': 'Ana', 'age': 17}  
- Summary  
A Namespace from argparse is:  
an object created by parse_args()  
stores argument values as attributes  
easy to access (using dot notation)  
similar to a simple class instance  
convertible to a dictionary using vars()  

---

**Prompt 9:**  
- What are these commands: - m, -o when running python in the terminal? how can I use them? 

**Response 9:**  
When you run Python from the terminal, there are several command-line options (flags) you can use to change how Python behaves. The ones you asked about—-m, and -o—each have a specific purpose. Let’s break them down carefully.

1. -m — Run a module as a script  
Purpose:  
Run a Python module or package as a script without needing its .py file path.  
Syntax:  
python -m module_name [args]  
Example 1: Run http.server    
python -m http.server 8000  
Starts a simple HTTP server on port 8000  
Useful for testing websites locally  
Example 2: Run pytest  
python -m pytest test_file.py  
Runs pytest without having to type pytest if it’s not globally installed  
✅ Use -m whenever you want to execute a module installed in Python or a library.  
2. -O — Optimize bytecode  
Purpose:  
Runs Python in optimized mode, which removes assert statements and sets __debug__ to False.  
Syntax:  
python -O script.py  
Effects:  
assert statements are ignored  
.pyo files (optimized bytecode) are generated instead of .pyc  
Example:  
test.py  
assert 2 + 2 == 5  
print("Done")  
Normal run:  
python test.py  
AssertionError  
Optimized run:  
python -O test.py  
Done  



# Shroom Raider Bonus

    BONUS FEATURES TO BE CREDITED:
    1. Custom sprites and animations for everything
        a. The player and player animations
        b. The Tiles: Water, Concrete, Grass
        c. The Objects: Trees, Rocks, Mushrooms
        d. The Items: Axe and Flamethrower
    2. A Main Menu
        a. Custom Main Menu Animations
        b. Custom Main Menu Art
        c. Level Select
        d. Leaderboards Display
        e. Controls Window
    3. A persistent leaderboard that is stored in a separate file
        a. Users are ranked based on the number of moves it took for them to complete the level
        b. The user can add a username and their number of moves right after completing a level
        c. The stored leaderboard can be viewed in the main menu
        d. Every level has its own separate leaderboard
    4. A graphical interface (pyxel)
    5. Animations
        a. Special player animations
        b. Water animations
        c. Mushroom Animations
    6. New Tiles, Objects and Items
        a. Ice - Slippery tile. If Laro walks on it, he keeps moving in the same direction until he gets stopped by a tree or lands on a different tile.
        b. Lilypad - Sinks after Laro steps on it. It is a temporary safe tile, after Laro gets off the lilypad, it then becomes a water tile. If a rock is pushed into a lilypad tile, the lilypad sinks and the tile becomes a concrete tile.
        c. Open door, Closed door, Switch - Open doors are safe tiles laro can safely pass, while closed doors are deadly and kills Laro if he walks on it. Rocks can be moved across doors, either open or closed, but the closed doors still remain deadly. The switch changes the state of open and closed doors, with open doors becoming closed and closed doors becoming open.
        d. Submarine - New item that lets Laro traverse water. The item is immediately used after he goes into the water and is consumed once he goes out. He will stay in the submarine until he goes to a different type of tile.
    7. Custom SFX
    
## I. How to use

### 1. python3 -m pip install -r requirements.txt

### 2. There are 3 main python scripts for the Shroom Raider bonus

> i. Shroom_Raider.py

> ii. Main_Menu.py

> iii. Game_Engine.py

### 3. Running the game:
#### 3.a. Running the game's Main Menu by itself

    python3 Main_Menu.py

This will only run and initialize the Main Menu python class. It will contain 3 buttons: play, leaderboard, and controls

##### CONTROLS WINDOW:
This shows a basic window with all the controls and game mechanics

>W - Move up

>A - Move left

>S - Move down

>D - Move right

>P - Pick up an item on the ground

>R - Restart the game

>Q
>>a.) If the player is on the game engine, quit the main menu

>>b.) If the player is on the main menu, quit the python script

>Included in the Controls window:

>>Player objective: Collect all mushrooms

>>Using items: Items are used as the player moves on the related tile


##### LEADERBOARD WINDOW:

Leaderboard window displays the saved leaderboard on a separate file. It displays the level number on the top, the saved names and the number of moves a player had on a level, and four buttons 

>a.) Top left arrow button - Go back to main menu

>b.) Bottom left arrow button - View the leaderboard in the previous level

>c.) Bottom right arrow button - View the leaderboard in the next level

>d.) Delete - Deletes the saved names and number of moves in the current level leaderboard.


##### PLAY WINDOW/LEVEL SELECT
Displays the built-in levels and a level select menu. The player can select from 1-12, with 1-6 utilizing core features, and 7-12 utilizing both core and new features.


#### 3.b. Running the game's Game Engine on itself 

    python3 Game_Engine.py

Running this will play the game on a selected level. On default, running this python file will run the debug_level.txt file. If there is an additional argument:

    python3 Game_Engine.py -m <level_name.txt>

>(Change the level_name.txt with the file name you want to play)

>(The text file of the level should be located in the levels folder)

This will instead open the specified text file.

Running the Game Engine, it will call a function named restart_game(), even when first started, where it will initialize all objects that the world/game board needs:

>i. Player

>ii. Tiles

>iii. Objects

>iv. Items

##### class Player 

>- Contains Laro's asset and the current states he is in. It also contains his logic, possible moves, and animation.

>- ASCII: "L"

##### class Tiles 
>- Considered as the floor of the game board. This is where the player, objects, and items are placed on.

>Details and ASCII

>>Core:

>>>Open/grass tile: "."
>>>- SAFE. Default tile where players, objects, and items load on.

>>>Water tile: "~"
>>>- DEADLY. If Laro walks on in, he will die and the player loses.

>>>Concrete tile: "_"
>>>- SAFE. If Laro pushes a rock into water, the water and rock will turn into concrete and it will become a safe tile

>> Bonus:
>>>Ice Tile: "I"
>>>- SAFE. If Laro walks onto this tile, he continues walking in his current direction until he eventually lands on a different tile or hits a tree.

>>>Lilypad Tile: "B"
>>>- FIRST SAFE, THEN BECOMES DEADLY. After the player lands on it and he walks to a different tile, the lilypad disappears and becomes a water tile.
>>>- Fun fact: Lilypad was originally supposed to be "broken ice", hence the ASCII "B"


##### class Objects 
>- Considered as the world objects Laro can interact with. These objects have special interactions with Laro, Tiles, and Items.

>Details and ASCII

>>Core:

>>>Tree: "T"
>>>- SAFE. Blocks Laro from moving into this tile
>>>- SPECIAL INTERACTIONS:

>>>- - a. If a player is holding an axe, it will cut down the tree on the tile the >>>player is moving to

>>>- - b. If a player is holding a flamethrower, it will burn the tree Laro is moving to and all orthogonally adjacent trees to the burnt tree.

>>>Rock: "R"
>>>- SAFE. Acts as a push-able object Laro can move. If Laro moves into a tile with a rock and the rock can move into that direction, laro moves and the rock moves. If Laro moves into a tile with a rock but the rock cannot move into that direction, Laro doesn't move and the rock doesn't move
>>>- SPECIAL INTERACTIONS:
>>>- - a. If the rock is pushed on an open tile or a concrete tile, the rock will be pushed.
>>>- - b. If the rock is pushed into a tile with water, the water and rock will become concrete
>>>- - c. If the rock is pushed into a tile with an item, a tree, a mushroom, or another rock, it cannot be pushed.
>>>- BONUS INTERACTIONS
>>>- - d. If the rock is pushed on an Ice Tile, Laro will keep pushing the rock until the player cannot push it any further
>>>- - e. If the rock is pushed on a lilypad tile, the lilypad breaks and the water tile will become a concrete tile. 
>>>- - f. If the rock is pushed into a close/open door, it will be pushed no matter the state of the door.
>>>- - g. The rock cannot be pushed towards the submarine item or the switch object.

>>>Mushroom: "+"
>>>- SAFE. The object Laro is collecting. There is a set amount of mushrooms per level that Laro needs to get to.
>>>- SPECIAL INTERACTIONS: 
>>>- - If the player moves to a tile with a mushroom, his mushroom count will go up.
>>>- - If the player has moved to a tile with the final mushroom, he wins the level.

>>Bonus:

>>>Open door: "d"
>>>- SAFE. This acts as a special tile related to the closed door and the switch. In this specific state, Laro can safely move through this tile and push a rock through.

>>> Closed door: "D"
>>>- DEADLY. This is the other state of the open door. If Laro walks through this, he dies and the player loses. Laro can still push a rock into the tile with the closed door as long as he doesn't move into the closed door himself.

>>> Switch: "S"
>>>- SAFE. Switches the states of all closed doors and open doors. All open doors become closed, and all closed doors become open.

##### class Items 
>- Considered as the things Laro can pick up and store in his backpack. These items have special interactions when Laro is holding them with Tiles and Objects. If Laro is already holding an item, then he cannot pick up another one.

>Details and ASCII

>>Core:

>>>Axe: "x"
>>>- If Laro is holding an axe and he moves into a tree, he cuts down that tree.

>>>Flamethrower: "*"
>>>- If Laro is holding a flamethrower and he moves into a tree, he burns that tree and all orthogonally adjacent trees.

>>Bonus:
>>>Submarine: "k"
>>>- If Laro is holding this item and moves into a tile with water, he transforms into a submarine and he can safely traverse the water. The instance Laro moves into a different tile, open, concrete, ice, or lilypad, he will go back to being human and loses the submarine item.


After initializing all game board object classes, their coordinates, and the level data from the text file, Pyxel runs the gameplay loop

update() => draw() => update() => draw() = > update().....

Update should contain the main logic. Draw contains the functions of what the game should output/draw on the screen.
 
The functions within the Game Engine and Main Menu will be discussed more in section III.

#### 3.c Running the Game as a whole, both Main Menu and Game Engine

    python3 Shroom_Raider.py

This will contain an update and draw function outside of the Main Menu and Game classes. The player has 4 actions in the main menu:

- i. Play button
- ii. Leaderboard button
- iii. Controls button
- iv. Q or esc to quit the program

Once the player has clicked on a level in the level select window. The Shroom Raider class parses the level data from the text file chosen and puts the information needed into the Game Engine. It then now calls the update() and draw() of the game engine instead of the Main Menu. Hence the Game Engine will now start.

From the Game Engine, there are 4 distinct outcomes outside of the gameplay loop
- i. R - Restarts the whole stage and resets the position of every world object
- ii. Q - Quits to the main menu 
- iii. Game state => Game won: Player can either add to the leaderboard database or quit to the menu via buttons.
- iv. Game state => Game lost: Player can either restart the game or quit to the main menu via buttons

If the player chooses to Quit via Q or the button, the Shroom Raider will go back to the Main Menu and run its update() and draw() instead of the Game Engine.

If the player chooses to Quit again in the Main Menu, the Shroom Raider python script will stop and exit the program.

From the level select when running the Shroom_Raider.py script, if the player clicks a button, it will transfer that into a parse function and get the information from the ASCII representation in the selected text file. These parsed information will then be put into the Game class as parameters in the initialization. This will then use and run the update and draw functions of the Game_Engine.py.



## II. How the game and functions work

This section will be divided into the 3 main python scripts:
>i. Main_Menu.py

>ii. Game_Engine.py

>iii. Shroom_Raider.py

### Main Menu
The main menu works by having 4 classes imported from a different python script. This other python script, named menu_assets.py, contains all the classes and different variables the main menu uses.

1. Animation Class
- This contains all the animations the main menu uses
- Currently Includes:
- - The sun 
- - The walking Laro
- - The main title

2. Button Class
- This contains all the buttons the main menu uses
- Currently Includes:
- - Play
- - Leaderboard
- - Controls
- - All the buttons in the level select (1 - 12)

3. Window Class
- This contains all the window pop-ups that show once you've clicked a button
- Currently Includes:
- - Play Window/Level Select
- - Leaderboard Window
- - Controls Window

4. Leaderboard Display
- This is a class used once the Leaderboard window has shown up in the screen. This class is used to write the names and the number of moves recorded on the leaderboard database.
- To write the names in the Leaderboards window:
- - The names are retreived from the SQLite database
- - For every letter in the alphabet, there is a corresponding asset variable containing where that letter can be found in the world_assets.pyxres file.
- - The world_assets.pyxres file contains all the assets, menus, and animations for the game
- - This class then draws every letter with an offest from the previous one to make the text readable
- - After every letter of the first name has been written, it will then add an offset to make the next text be written beneath the first text. This class does this for the top 10 players in a level.
- - To draw the number of moves, it uses the same logic, but instead draws it to the right of the names

Going back to the Main_Menu.py script, it runs the draw() and update() functions continuously

In the update(), it continuously checks for the player's mouse position to see if it is hovering on any buttons. If the player is hovering, then the appropriate function will change the asset of the button to a different color. The update() also checks if the player has clicked a button and will run the appropriate functions to show a window.

Each window has a hiding and showing function where it hides and shows the window.

Each window also contains a clicked variable to know if the window should enter/exit the screen

For the leaderboard window, it first shows level 1 and the top 10 playes with the least number of moves in level 1. If you click the button on the bottom right, it moves to level 2. This is because the main menu keeps track of the index and keeps it between 0 - 11. Then all the level data is contained in a list from level_1 to level_12. To change to another level, you click the arrow buttons which changes the index.

To actually get the information for the leaderboard, it gets the information from the SQLite database where names and moves are stored if the player adds it to the leaderboard after they finish a level.

The leaderboard.py stores base functions necessary to facilitate the leaderboard. These include initiating the leaderboard.db file, and creating a table for each level within the .db file which houses the respective user data, along with the move counts. Outputting the values are arranged in ascending order, which then gets taken by the functions within Game_Engine.py.

After checking the update() function, pyxel will then call the draw() function to show the assets on the window. It draws all the animation assets, the buttons that are needed, and if a button has been clicked, the corresponding window. 

### Game Engine
The Game Engine works similarly to the main menu. It has a separate file containg all the classes named world_objects.py. This contains 5 different classes:

1. Player class
- Contains all the player's information such as coordinates, target_coordinates (for movement), direction, asset_x and asset_y (for loading the character assets from the world_assets.pyxres file), held item, and variables for special interactions with the game board.
- This also contains the player logic movement which grabs the user's keyboard inputs and converts it into the proper action

2. Tiles class
- Contains all the tiles in the world, their asset information, and their coordinates. 
- It also contains an update function for the animation for specific tiles.
- For the grass/open tile, it has a unique function called identify neighbors where it scans it's neighboring coordinates to see if these are also grass tiles. This will then change the asset used when drawing that specific grass tile. So corners, edges, and middle grass tiles have different assets when drawn into the game.

3. Objects class
- Contains all the objects in the world, their asset information, and their coordinates.
- Also contains an update function for the animation of some objects.

4. Items class
- Contains all the items in the world, their asset information, and their coordinates.

5. UI class
- Contains all the information for UI to be drawn in the world
- Current UI includes:
- - Mushroom count
- - Current item held
- - Pick-up prompt

- After the game finishes, UI also includes:
- - The window for the game won/loss prompt
- - The buttons for the functionality after the game

Going back to the Game Engine python script, it uses all of these classes to create the instances in the game board.

Same as the main menu, it alternates between the update and draw functions.

Before the core gameplay loop, it first creates all the objects in the world and stores their coordinates. These coordinates are the main logic of how the game's collision system works.

Next, Laro's (player) coordinates are also recorded so that it can be compared to the coordinates of Tiles, Objects, and Items.

The coordinates retreived from the ASCII text file are first parsed and adjusted so that the island is surrounded by water.

After the world objects' coordinates are created and all the relevant information for these objects are stored, the main gameplay loop is ready to play

In the update function:
>It first calls the player logic to grab any user input. This user input is then processed and used to change the coordinate of the player

> Next, the collision function is checked to see if the player's move is valid or invalid. If it is invalid, the player will not move. If it is valid, the player will move. If the player contains a special interaction with the tile/object/item his new coordinate is on, then that interaction will now occur.

> After player movement and collision logic, the animation stored in the tiles and objects are now played

> And lastly, the functions check to see if the player has input a "R" or "Q" to either restart or quit the game respectively

> Cool Fact: All of this runs in a single frame and pyxel runs at 30 frames per second

After the update function, the draw function is now called:
> The draw function draws the player, tiles, objects, and items on the screen

> To create the illusion of depth, world objects are drawn from left to right, top to bottom.

> This means that the function draws coordinates from the very upper left all the way down to the lower right of the screen

> Instead of drawing the whole world/game board, only a specified range will be drawn. This range is based off the player's position and the range the camera can see. This means that if the camera were to be unlocked from the player, it would see nothing else except the blank water tilemap drawn underneath the whole map.

> First, the tiles are drawn to make sure they are beneath the player, objects, and items.
> Then everything else is drawn on top of the tiles.

This is the main gameplay loop. After the player has lost or won, the function will stop calling player logic and collision. It will instead run the windows for the Game Over or Game Won UI.

i. If the player lost:
> A restart button and a quit button will appear alongside the game lost window. The restart and quit buttons will do exactly as it says. If the player ran the Shroom_Raider.py, the quit button will lead back to the Main Menu. If the Game_Engine.py was run as a standalone, it will exit the program

ii. If the player won and collected all the mushrooms:
> A leaderboard button and a quit button will appear alongside the game won window. The quit will work exactly the same as if the player had lost. The leaderboard will open a new window when clicked, it will ask for the user's name and show how many moves it took for the player to beat the level. After clicking add, it will then add their username and number of moves to a separate file for the database. Once a user has entered their name, they will not be able to open the leaderboard window any more. They would have to complete the level all over again.


### Shroom Raider
The Shroom Raider python script basically combines both main menu and game engine files. It keeps track of the states of the game and main menu using a variable. Once this variable, change_state, becomes true, the Shroom Raider will switch from running the update and draw functions of one file and will run the other's update and draw files. This is the main functionality of the Shroom Raider python script, to combine and seamlessly transition from main menu to the game engine and vice versa.


## III. How to modify the Game
1. Player wants to try a custom level
> To do this, a player must simply write their desired level in a separate text file and add that into the levels folder

> Insert the number of rows and replace R, insert the number of columns and replace C, and replace the ASCII GRID with the level you want

**SAMPLE**

    9 10
    TTTTTTTTT
    T...+...T
    T.~~~~~~~
    T...R.TBT
    T.T.LTT.T
    T.x_k_*.T
    T.d.R.D.T
    TII.SBB.T
    TII.SBB.T
    TII.T...T
    TTTTTTTTT


    R C
    <ASCII GRID>



    ASCII REPRESENTATIONS
    TILES

    . - Open tile

    ~ - Water tile

    B - Lilypad

    I - Ice

    _ - Concrete

    OBJECTS

    R - Rock

    T - Tree

    S - Switch

    d - Opened door

    D - Closed door

    + - Mushroom

    ITEMS

    x - Axe

    k - Submarine

    * - Flamethrower

> To run the custom level:

    python3 Game_Engine.py -m <CUSTOM_LEVEL.txt>

2. Change Game Sprites

> Install Pyxel

> Run:
    pyxel edit world_assets.pyxres

3. Add custom Tiles/Objects/Items

- To add custom tiles/objects/items

i. Create an instance in the restart_game() function

ii. Add the functionalities in the collision_check() and write what happens when Laro collides with that new tile/object/item


## IV. References

YouTube References:

1. Pyxel Tutorial: https://youtube.com/playlist?list=PLp_k-oh2bNHairxWQK_SYL5Me_OBJYJs8&si=COj13Pe_d_8RZp3f

2. Functions vs Classes: When to Use Which and Why?: https://youtu.be/txRTzljmV0Q?si=59ecIdkPlv6uquT3

3. Python Classes in 1 Minute: https://youtu.be/yYALsys-P_w?si=gtDNtoe1DOIyh6Rs

4. What exactly is 'self' in Python? [Easy Explanation]: https://youtu.be/JH4q65dZPvY?si=_G_0yX-M_lZNhTev

Pyxel Functions Documentation:

5. https://pypi.org/project/pyxel/1.2.8

6. Pokemon as inspiration for the sprites

7. ChatGPT transcript:


    **Me**: Okay John, imagine you're an expert in Python, and more specifically the module Pyxel

    
    
    **ChatGPT**: Got it — I’m “John,” the Python and Pyxel expert 😎
    What would you like me to help you with — game logic, rendering, optimization, or something else in Pyxel?

    
    
    **Me**: Is pyxel OOP?

    
    
    
    **ChatGPT**: """Excellent question — short answer: Pyxel can be OOP, but it doesn’t require OOP.

    Let me explain 👇

    🧩 Pyxel itself is not inherently object-oriented

    Pyxel (the library) is a procedural-style framework — meaning you interact with it mainly through functions and a global state (like pyxel.init(), pyxel.cls(), pyxel.text(), etc.).

    You can write a fully working Pyxel game without using any classes at all, like this:

    import pyxel

    def update():
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()

    def draw():
        pyxel.cls(0)
        pyxel.text(50, 50, "Hello, Pyxel!", 7)

    pyxel.init(160, 120)
    pyxel.run(update, draw)


    That’s purely procedural.

    💡 But you can use OOP with Pyxel

    Most developers do wrap Pyxel games in classes because it makes larger projects easier to manage.
    Here’s the OOP equivalent of the same code:

    import pyxel

    class App:
        def __init__(self):
            pyxel.init(160, 120)
            pyxel.run(self.update, self.draw)

        def update(self):
            if pyxel.btn(pyxel.KEY_Q):
                pyxel.quit()

        def draw(self):
            pyxel.cls(0)
            pyxel.text(50, 50, "Hello, Pyxel!", 7)

    App()


    Here, App is an object that owns the game’s state and behavior.
    This is often preferred because it allows you to have:

    Player or enemy classes

    Object managers

    Cleaner encapsulation of logic

    🧠 In short
    Style	Used by default	Recommended for	Example
    Procedural	Pyxel core API	Tiny or demo projects	Simple script
    OOP	Developer’s choice	Full games or structured code	Using class App

    Would you like me to show you how to make a small OOP Pyxel game (like a bouncing ball or player movement)?"""

    
    
    **Me**: As a beginner python programmer who had a tasked in creating a game, would it be better in learning OOP or should I just write my code using regular functions?

    
    
    **ChatGPT**: """Excellent and very honest question 👏

    Here’s the simple answer:

    Start with functions first — then move to OOP once your game starts getting complex.

    Let’s unpack that with some reasoning 👇

    🧱 1. When you’re just starting out…

    If you’re still learning the basics of Python (loops, conditionals, variables, etc.), writing your Pyxel game using functions is completely fine — and even better for learning.

    Example:

    import pyxel

    x = 60
    y = 60

    def update():
        global x, y
        if pyxel.btn(pyxel.KEY_RIGHT):
            x += 1
        if pyxel.btn(pyxel.KEY_LEFT):
            x -= 1

    def draw():
        pyxel.cls(0)
        pyxel.circ(x, y, 5, 11)

    pyxel.init(160, 120)
    pyxel.run(update, draw)


    ✅ Easy to understand
    ✅ You only focus on how the game works
    ❌ Harder to manage if the game gets big (e.g., multiple enemies, score system, power-ups)

    🧩 2. When your game grows larger

    Once you start adding:

    A player with properties (x, y, hp, score)

    Enemies that move independently

    Bullets, collisions, or levels

    Then it becomes a nightmare to manage with just global variables.
    That’s when you should introduce OOP — not because it’s required, but because it simplifies your life.

    Example (OOP version of above):

    import pyxel

    class Player:
        def __init__(self):
            self.x = 60
            self.y = 60

        def update(self):
            if pyxel.btn(pyxel.KEY_RIGHT):
                self.x += 1
            if pyxel.btn(pyxel.KEY_LEFT):
                self.x -= 1

        def draw(self):
            pyxel.circ(self.x, self.y, 5, 11)

    class App:
        def __init__(self):
            pyxel.init(160, 120)
            self.player = Player()
            pyxel.run(self.update, self.draw)

        def update(self):
            self.player.update()

        def draw(self):
            pyxel.cls(0)
            self.player.draw()

    App()


    ✅ Easier to expand
    ✅ Clearer organization
    ✅ Natural transition into real-world programming

    🔑 My advice for you

    Start small using functions — understand how Pyxel’s game loop works (update, draw).

    When it gets messy, refactor it into classes.

    Learn OOP concepts as you need them, not all at once.

    That way, you’ll be learning both game logic and OOP naturally, instead of forcing yourself to learn OOP from theory first."""

    

    **Me**: What is col in pyxel



    **ChatGPT**: """Excellent question — this one trips up a lot of beginners 👏
    In Pyxel, col stands for “color”, and it refers to a color index number from Pyxel’s built-in 16-color palette 🎨
    Let’s go over everything you need to know 👇

    🎨 1. What col means
    Whenever you draw something in Pyxel — text, shapes, sprites — you’ll often see a parameter called col.
    Example:
    pyxel.text(10, 10, "Hello!", 7)

    Here:


    10, 10 → x and y coordinates


    "Hello!" → text to display


    7 → col (color)


    So col is just an integer from 0 to 15 representing one of Pyxel’s 16 colors.

    🌈 2. Pyxel’s 16-color palette
    Here’s the official palette (0–15):
    Color CodeColor NamePreview0Black▉1Dark Blue▉2Dark Purple▉3Dark Green▉4Brown▉5Dark Gray▉6Light Gray▉7White▉8Red▉9Orange▉10Yellow▉11Green▉12Blue▉13Indigo▉14Pink▉15Peach▉
    (You can see this palette in Pyxel’s docs or by pressing F1 in the Pyxel editor.)

    🧩 3. Examples of col in action
    Drawing text:
    pyxel.text(10, 10, "Score: 100", 10)
    # Displays yellow text

    Drawing a rectangle:
    pyxel.rect(20, 20, 40, 30, 8)
    # Draws a red rectangle

    Drawing a circle:
    pyxel.circ(80, 60, 10, 11)
    # Draws a green circle


    🧠 4. Why Pyxel uses color indexes (not RGB)
    Pyxel is designed to feel like retro consoles from the 8-bit era —
    those systems didn’t use millions of colors, just a limited palette.
    So instead of writing:
    color=(255, 128, 64)

    like in Pygame,
    you just pick a color index:
    col = 9  # Orange

    This makes the style consistent and keeps your game looking authentically “pixel art.”

    🔧 5. Changing the palette (advanced)
    You can modify Pyxel’s color palette if you want a custom look:
    pyxel.colors[7] = 0xFF77AA

    That changes color index 7 (white) to a pinkish color.
    But this is optional — beginners usually stick to the default 16.

    🧭 TL;DR
    TermMeaningExamplecolColor index (0–15)pyxel.rect(10, 10, 20, 20, 9)Range0–1516 preset colorsWhyRetro aesthetic & simplicityLike NES/GB style games

    Would you like me to show you a simple Pyxel demo that displays all 16 colors on screen (like a color palette viewer)? It’s a great little reference for when you’re choosing colors in your game."""


    **Me**: How can I make it so that the default color isn't black. I want sprites to have an outline



    **ChatGPT**: """Excellent — you’re starting to think like a game artist and engine designer now 👏
    So, your goal is:

    You want to use transparency (so your sprite has an outline and doesn’t show black boxes),
    but you also want black (color 0) to be visible — not automatically treated as transparent.

    That’s a super common need once you start doing outlined characters or shadows.
    Here’s how to handle it properly 👇

    🧩 1. Understand what’s happening
    By default, color index 0 is just a color — black.
    But when you draw a sprite with pyxel.blt() and set colkey=0,
    you’re telling Pyxel:

    “Don’t draw any pixel that uses color 0 — treat it as transparent.”

    So if your sprite has black outlines using color 0,
    those outlines disappear, because they’re considered transparent. 😢

    🎨 2. Solution: Use a different color for transparency
    The trick is simple but very powerful:
    👉 Reserve one color index for transparency (e.g., color 15 or 6),
    and let color 0 stay black (for outlines, shadows, etc.).

    🧱 Step-by-step setup
    1️⃣ Pick a transparency color
    Let’s say you pick color 15 (peach) as the “invisible” one.
    In your sprite editor (Pyxel editor or code),
    paint the background of your sprite with color 15,
    not 0 (black).
    2️⃣ Use that color as the colkey
    When you draw the sprite:
    pyxel.blt(x, y, 0, u, v, w, h, colkey=15)

    Now, any pixel that’s color 15 will be transparent,
    but your black outlines (color 0) will show normally. ✅

    🧩 Example
    Let’s say you drew this 8×8 sprite in pyxel.image(0):
    PixelMeaning15Transparent (background)0Black outline7White fill
    You can draw it like this:
    pyxel.blt(50, 50, 0, 0, 0, 8, 8, colkey=15)

    Result:


    The white body is visible (7)


    The black outline is visible (0)


    The pink background (color 15) is invisible



    🧠 3. Optional: Redefine color 15 to a more neutral background
    If you don’t like seeing pink while editing,
    you can change its visible color to something less harsh using:
    pyxel.colors[15] = 0xAAAAAA  # light gray, for example

    Now in the editor, it’ll look nice,
    but still act as your transparent color in-game.

    ⚙️ 4. Quick recap
    TaskWhat to doKeep black outlines visibleDon’t use colkey=0 if 0 is your outlineHave transparencyChoose another color (e.g., 15) as your “clear” colorSet transparencypyxel.blt(x, y, 0, u, v, w, h, colkey=<your_transparency_color>)Optional tweakChange that color visually using pyxel.colors[...]

    🎮 Example code putting it all together
    import pyxel

    class App:
        def __init__(self):
            pyxel.init(160, 120)
            pyxel.cls(6)

            # Create an 8x8 sprite manually
            for y in range(8):
                for x in range(8):
                    # Outline (color 0)
                    if x == 0 or x == 7 or y == 0 or y == 7:
                        pyxel.image(0).pset(x, y, 0)
                    # Fill (color 7)
                    elif x == 3 or y == 3:
                        pyxel.image(0).pset(x, y, 7)
                    # Transparent (color 15)
                    else:
                        pyxel.image(0).pset(x, y, 15)

            pyxel.run(self.update, self.draw)

        def update(self):
            if pyxel.btn(pyxel.KEY_Q):
                pyxel.quit()

        def draw(self):
            pyxel.cls(6)
            pyxel.blt(50, 50, 0, 0, 0, 8, 8, colkey=15)

    App()

    🟢 You’ll see:


    Black outline (0)


    White middle (7)


    Transparent background (15)



    🧭 TL;DR
    You WantWhat to DoBlack outlines visibleDon’t use color 0 as transparentTransparent backgroundUse a different color (e.g. 15) for colkeyCustom background colorChange pyxel.colors[15] to any RGB hexBest practiceReserve one color index just for transparency

    Would you like me to show you how to load a .pyxres file with this setup (so your editor sprite background becomes transparent but black outlines remain visible)?"""



    **Me**: every when does pyxel.run call update and draw?



    **ChatGPT**: """
    Excellent question — this is key to understanding how Pyxel works under the hood ⚙️
    Here’s the breakdown 👇

    🕹️ pyxel.run(update, draw) loop
    When you call:
    pyxel.run(update, draw)

    Pyxel starts its main game loop, which automatically calls your two functions like this:
    update() → draw() → update() → draw() → ...

    🧩 Frequency:


    Pyxel runs at a fixed 30 frames per second (FPS) by default.


    That means:
    🕒 30 times per second, it calls:
    update()   # handle logic
    draw()     # handle rendering




    🧠 What each does:
    🌀 update()
    Runs once per frame to handle:


    Input (keyboard, mouse, gamepad)


    Game logic


    Movement


    Collisions


    Timers


    Animation updates


    Anything that changes state


    def update():
        if pyxel.btn(pyxel.KEY_RIGHT):
            player_x += 1


    🎨 draw()
    Runs once per frame after update() — it’s where you:


    Clear the screen (pyxel.cls())


    Draw sprites, shapes, text, etc.


    def draw():
        pyxel.cls(0)
        pyxel.text(10, 10, "Hello!", 7)


    ⚙️ You don’t need to manage timing manually
    Pyxel handles the FPS internally, so you don’t need to use sleep() or timers to control frame rate.
    However, you can manually count time using pyxel.frame_count:
    if pyxel.frame_count % 30 == 0:
        print("1 second passed")

    Because 30 frames = 1 second at default FPS.

    🔧 Advanced: Changing the FPS
    You can’t change FPS directly (it’s fixed at 30),
    but you can simulate slower or faster logic updates:
    if pyxel.frame_count % 2 == 0:
        update_enemy_positions()

    → This makes enemies update every 2 frames = 15 FPS behavior.

    🕹️ TL;DR
    FunctionPurposeCalled EveryExampleupdate()Handle logic, inputs1/30 secondMove player, check keysdraw()Render visuals1/30 secondDraw sprites, backgroundspyxel.frame_countFrame timerAlways increasingUse for timing

    Would you like me to show a quick visual demo (in code) of how you can prove that update() and draw() are called 30 times per second (e.g., with a frame counter and toggling color)?"""



    **Me**: pyxel, btnr vs btn vs btnp vs btnv



    **ChatGPT**: """
    Excellent question — this is one of the most confusing but most powerful parts of Pyxel’s input system 👇

    Pyxel has four main button-check functions, each for a different timing purpose.

    🎮 Quick summary table
    Function	Meaning	Triggers When	Example use
    pyxel.btn()	Button held down	Every frame while key is pressed	Move continuously while holding key
    pyxel.btnp()	Button pressed (once)	First frame key is pressed	Jump / Shoot / Open menu
    pyxel.btnr()	Button released	First frame key is released	Stop shooting / lift key
    pyxel.btnv()	Button press with repeat	First frame + repeats after delay	Menu navigation, text scrolling
    🧠 1. pyxel.btn(key)

    Think “button held”

    Returns True every frame the key is pressed.

    Example:

    if pyxel.btn(pyxel.KEY_RIGHT):
        player.x += 1


    👉 Player moves continuously as long as you hold → useful for smooth motion.

    🧠 2. pyxel.btnp(key, hold=0, period=0)

    Think “button pressed (p = press)”

    Returns True only on the frame the button was first pressed.

    Example:

    if pyxel.btnp(pyxel.KEY_SPACE):
        player.jump()


    👉 Triggers once — even if you hold space.

    Extra parameters:

    pyxel.btnp(key, hold=10, period=5)


    After 10 frames of holding, it will auto-repeat every 5 frames (like holding a key in a text editor).

    So:

    hold = delay before repeating

    period = how often to repeat

    🧠 3. pyxel.btnr(key)

    Think “button released (r = release)”

    Returns True only on the frame the button is released.

    Example:

    if pyxel.btnr(pyxel.KEY_SPACE):
        player.stop_charging()

    🧠 4. pyxel.btnv(key)

    Think “button value (v = value)”

    Returns 0 or 1 instead of False or True.

    It’s mainly used for combining with math, like analog-style input or gamepads.

    Example:

    dx = pyxel.btnv(pyxel.KEY_RIGHT) - pyxel.btnv(pyxel.KEY_LEFT)
    dy = pyxel.btnv(pyxel.KEY_DOWN) - pyxel.btnv(pyxel.KEY_UP)

    player.x += dx
    player.y += dy


    👉 It’s like a numeric version of btn().

    🧩 Example comparing all four
    if pyxel.btn(pyxel.KEY_SPACE):
        print("Held")

    if pyxel.btnp(pyxel.KEY_SPACE):
        print("Pressed")

    if pyxel.btnr(pyxel.KEY_SPACE):
        print("Released")

    if pyxel.btnv(pyxel.KEY_SPACE):
        print("Value:", pyxel.btnv(pyxel.KEY_SPACE))


    If you hold space for 5 frames, this happens:

    Frame	btn	btnp	btnr	btnv
    1	✅	✅	❌	1
    2	✅	❌	❌	1
    3	✅	❌	❌	1
    4	✅	❌	❌	1
    5	❌	❌	✅	0
    🕹️ TL;DR
    Function	When it’s True	Typical Use
    btn()	While key held	Movement
    btnp()	On press	Jump, attack, menu select
    btnr()	On release	Stop charge, toggle
    btnv()	Numeric (1/0)	Vector input

    Would you like me to show you an animation movement example that uses all of them together (e.g. walk on hold, jump on press, attack on release)?"""






Note to the professors: Play level 12 if you want to have a bad time ":)"