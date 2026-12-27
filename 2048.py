import random, copy, typing

INPUTS = ["w", "a", "s", "d", "left", "right", "down", "up", "save", "recover", "?"]
SAVE_INPUTS = ["new", "load", "x"]
FILE_NAMING_GUIDE = """
> You MUST avoid spaces and special characters
> Try using snakecase (eg, 'snake_case') with underscoring and full lowercase
> Avoid putting in a filetype - this program will automatically do it AFTER. Please only provide a NAME."""
COLOUR_PAIRINGS = {
    "˚.⋆꒰১ ໒꒱⋆.˚ 2048 ˚.⋆꒰১ ໒꒱⋆.˚": [255, 209, 220],
    2: [234, 114, 134],
    4: [234, 178, 129],
    8: [227, 225, 159],
    16: [169, 196, 132],
    32: [93, 147, 123],
    64: [160, 124, 167],
    128: [244, 164, 191],
    256: [245, 209, 182],
    512: [163, 178, 210],
    1024: [191, 222, 216],
    2048: [191, 121, 109]
    }
COMMAND_GUIDE = """
List of available commands:
> 'w' and 'up': swipes the board up!
> 'a' and 'left': swipes the board left
> 's' and 'down': swipes the board downwards
> 'd' and 'right': swipes the board right!
> 'save': saves your game into a file so you can play it another time :)
> 'recover': loads your previous game up (WARNING: you'll lose your current game, so save that first!)
> '?': access this commands sheet
"""

def main():
    """Main program hosting the game"""
    
    while True:
        #welcome player
        input("Welcome to 2048! Type anything to start.\n> ")
        print("YAy!")
        
        #set up game resources
        grid = make_grid()
        
        #goes to main game loop
        score, turns = main_loop(grid)
        
        #ends game with a message and display
        print("Oops! The board is full now. Game over.")
        print(f"FINAL SCORE: {score}. TURNS TAKEN: {turns}")
        
        #waits until player wants to play again, then clears board and iterates again
        get_play_again()
        #print("\033c", end="")
        
    
def get_play_again():
    """Waits until player wants to play again"""
    
    play_again = False
    while not play_again:
        #asks player if they want to play again
        action = input("Type 'Y' to play again!\n> ").strip().lower()
        
        #checks player's action
        if action == "y":
            #if they type 'y', the loop ends - so does the procedure
            play_again = True
        else:
            pass


def main_loop(grid : list) -> tuple[int, int]:
    """The main game loop."""
    
    score = 0
    turns = 0
    alert = ""
    
    game_over = False
    while not game_over:
        
        new_alert = ""
        
        #display + edit stats
        print(ansi_stitch("˚.⋆꒰১ ໒꒱⋆.˚ 2048 ˚.⋆꒰১ ໒꒱⋆.˚", 0))
        print(f"SCORE: {score}, TURNS: {turns}")
        turns += 1
        
        #displays the grid
        display_grid(grid) 
        
        #display persistent alert
        print(alert)
        
        #gets player's action
        action = get_action()
        
        #modifies game variables based on action
        if action == "save":
            new_alert = save_game(grid, turns, score)
            turns -= 1
        elif action == "recover":
            turns -= 1
            game_objects, alert_increment = recover_game()
            new_alert += alert_increment
            if len(game_objects) == 3:
                turns = game_objects["turns"]
                score = game_objects["score"]
                grid = game_objects["grid"]
        elif action == "?":
            new_alert = COMMAND_GUIDE
        else:
            grid, score_inc = work_on_action(action, grid)
            score += score_inc
            grid, game_over = spawn_block(grid)
            
        print("Alert " + new_alert)
        
        print("\033c", end="")#clears screen
        
        if game_over:
            break #if game over, ends the program
        
        if not new_alert:
            alert = ""
        else:
            alert = new_alert
    
    return score, turns
        

def get_action() -> str:
    """Takes player input and validates answer, looping over."""
    
    print("Make your move.")
    valid_input = False
    while not valid_input:
        action = input("Use WASD to control, or type direction out manually!\n> ").strip().lower()
        if action in INPUTS:
            return action
        else:
            print("Looks like you didn't enter a valid option. Please try again.")
    
    return action
        
    
def work_on_action(action : str, grid : list) -> tuple[list, int]:
    """Processes the direction the player asked to move in."""
    
    score_inc = 0
    
    if action in ["left", "a"]:
        """Left merge"""  
        
        grid = slide_nums_left(grid)
                
        first_loc = [0, 0]
        second_loc = [0, 0]
        while True:
            if first_loc[1] == 3 and first_loc[0] < 3:
                #selection when new line is needed
                first_loc[0] += 1
                first_loc[1] = 0
            elif first_loc[1] == 3 and first_loc[0] == 3:
                break
            
            second_loc[0], second_loc[1] = first_loc[0], first_loc[1] + 1
            first_num = get_num(first_loc, grid)
            second_num = get_num(second_loc, grid)
            
            if first_num:
                if first_num == second_num:
                    grid, score_inc = change_grid(second_loc, first_loc, grid)
            first_loc[0], first_loc[1] = second_loc[0], second_loc[1]
            
        grid = slide_nums_left(grid)
        
            
    elif action in ["right", "d"]:
        """Right merge"""  
        
        grid = slide_nums_right(grid)
        
        first_loc = [0, 3]
        second_loc = [0, 0]
        while True:
            if first_loc[1] == 0 and first_loc[0] < 3:
                first_loc[0] += 1
                first_loc[1] = 3
            elif first_loc[1] == 0 and first_loc[1] == 0:
                break
            
            second_loc[0], second_loc[1] = first_loc[0], first_loc[1] - 1
            first_num = get_num(first_loc, grid)
            second_num = get_num(second_loc, grid)
            
            if first_num:
                if first_num == second_num:
                    grid, score_inc = change_grid(second_loc, first_loc, grid)
            first_loc[0], first_loc[1] = second_loc[0], second_loc[1] 
            
        grid = slide_nums_right(grid)
            

    elif action in ["up", "w"]:
        """Upwards merge"""
        
        grid = slide_nums_up(grid)
        
        first_loc = [0, 0]
        second_loc = [0, 0]
        while True:
            #need to make a new row when the counter has reached the bottom, so that would be row 3 and column less than 3 
            #so then row is 0. 
            if first_loc[0] == 3 and first_loc[1] < 3:
                #after the reset the column needs to increase by 1. that's 1.
                first_loc[1] += 1
                #and then it goes back to the top so
                first_loc[0] = 0
            #then the loop needs to end once it reaches the bottom of the last column. so 3 and 3.
            elif first_loc[1] == 3 and first_loc[0] == 3:
                break            
            
            #second location should be right under first loc. so add 1 to row counter OH MY COORDINATES HAVE BEEN FLIPPED THIS WHOLE TIME SHOOT
            second_loc[0], second_loc[1] = first_loc[0] + 1, first_loc[1]    
            first_num = get_num(first_loc, grid)
            second_num = get_num(second_loc, grid)
            if first_num:
                if first_num == second_num:
                    grid, score_inc = change_grid(second_loc, first_loc, grid)
            first_loc[0], first_loc[1] = second_loc[0], second_loc[1] 
            
        grid = slide_nums_up(grid)
            
        
        
    elif action in ["down", "s"]:
        """Downwards merge"""
                
        grid = slide_nums_down(grid)
        
        first_loc = [3, 0]
        second_loc = [0, 0]
        while True:
            if first_loc[0] == 0 and first_loc[1] < 3:
                first_loc[1] += 1
                first_loc[0] = 3
            elif first_loc[1] == 3 and first_loc[0] == 0:
                break            
            
            second_loc[0], second_loc[1] = first_loc[0] - 1, first_loc[1]    
            first_num = get_num(first_loc, grid)
            second_num = get_num(second_loc, grid)
            if first_num:
                if first_num == second_num:
                    grid, score_inc = change_grid(second_loc, first_loc, grid)
            first_loc[0], first_loc[1] = second_loc[0], second_loc[1] 
            
        grid = slide_nums_down(grid)
        
    
    return grid, score_inc
  
  
def get_num(loc : list, grid : list) -> int:
    """Gets the value stored in given location on grid"""
    
    num = grid[loc[0]][loc[1]]
    
    return num


def change_grid(empty_loc : list, fill_loc : list, grid : list) -> tuple[list, int]:
    """Part of the merging section - empties the grid at empty_loc, doubles value at fill_loc"""
    
    grid[empty_loc[0]][empty_loc[1]] = 0
    grid[fill_loc[0]][fill_loc[1]] *= 2
    score_inc = grid[fill_loc[0]][fill_loc[1]]
    
    return grid, score_inc

  
def slide_nums_right(grid : list) -> list:
    """Slides all numbers to the right"""
    
    arrow = 3
    second_loc = [0, 0]
    for row, row_counter in zip(grid, range(4)):
        same = False
        while not same:
            copied = copy.deepcopy(grid)
            while arrow > 0:
                first_loc = [row_counter, arrow]
                second_loc[0], second_loc[1] = first_loc[0], first_loc[1] - 1
                first_num = get_num(first_loc, grid)
                second_num = get_num(second_loc, grid)
                if first_num == 0 and second_num != 0:
                    grid = swap_nums(first_loc, second_loc, grid)
                arrow -= 1
            
            if copied == grid:
                same = True
                
            arrow = 3
    
    return grid


def slide_nums_up(grid : list) -> list:
    """Slides all numbers upwards"""
    
    arrow = 0 #start from the most upward
    second_loc = [0, 0] 
    #needs to iterate through columns instead of rows
    for column_counter in range(4):
        same = False
        while not same:
            copied = copy.deepcopy(grid)
            while arrow < 3:
                first_loc = [arrow, column_counter]
                #second one should be directly downwards of it
                second_loc[0], second_loc[1] = first_loc[0] + 1, first_loc[1]
                first_num = get_num(first_loc, grid)
                second_num = get_num(second_loc, grid)
                if first_num == 0 and second_num != 0:
                    grid = swap_nums(first_loc, second_loc, grid)
                arrow += 1
                
            if copied == grid:
                same = True
                
            arrow = 0
    
    return grid


def slide_nums_down(grid : list) -> list:
    """Slides all numbers down"""
    
    arrow = 3 #start from the most downward
    second_loc = [0, 0] 
    #needs to iterate through columns instead of rows
    for column_counter in range(4):
        same = False
        while not same:
            copied = copy.deepcopy(grid)
            while arrow > 0:
                first_loc = [arrow, column_counter]
                #second one should be directly upwards of it
                second_loc[0], second_loc[1] = first_loc[0] - 1, first_loc[1]
                first_num = get_num(first_loc, grid)
                second_num = get_num(second_loc, grid)
                if first_num == 0 and second_num != 0:
                    grid = swap_nums(first_loc, second_loc, grid)
                arrow -= 1
                
            if copied == grid:
                same = True
                
            arrow = 3
        
    return grid
    

def slide_nums_left(grid : list) -> list:
    """Slides all numbers to the left"""
    
    arrow = 0
    second_loc = [0, 0]
    for row, row_counter in zip(grid, range(4)):
        same = False
        while not same:
            copied = copy.deepcopy(grid)
            while arrow < 3:
                first_loc = [row_counter, arrow]
                second_loc[0], second_loc[1] = first_loc[0], first_loc[1] + 1
                first_num = get_num(first_loc, grid)
                second_num = get_num(second_loc, grid)
                if first_num == 0 and second_num != 0:
                    grid = swap_nums(first_loc, second_loc, grid)
                arrow += 1
            
            if copied == grid:
                same = True
                
            arrow = 0
    
    return grid
                   
        
def swap_nums(loc_1 : list, loc_2 : list, grid : list) -> list:
    """Swaps the values stored in the given locations (helpful for the sliding functions)"""
    
    grid[loc_1[0]][loc_1[1]], grid[loc_2[0]][loc_2[1]] = grid[loc_2[0]][loc_2[1]], grid[loc_1[0]][loc_1[1]]
    
    return grid
      
    
def spawn_block(grid : list) -> tuple[list, bool]:
    """Spawns a new number on the grid"""
    
    #generate number to insert
    probability_point = random.randint(1, 10)
    if probability_point == 1:
        number = 4
    else:
        number = 2
        
    available_positions = []
    row_counter = 0
    for row in grid:
        row_counter += 1
        column_counter = 0
        for item in row:
            column_counter += 1
            if not item:
                available_positions.append([row_counter, column_counter])
    
    
    if available_positions:
        game_over = False
        random_position = random.choice(available_positions)
        grid[random_position[0] - 1][random_position[1] - 1] = number
        game_over = False
    else:
        game_over = True
    
    return grid, game_over
       
    
def make_grid() -> list:
    """Creates the initial grid with all-empty values"""
    
    grid = []
    #4 rows, 4 columns
    for i in range(4):
        row = []
        for i in range(4):#make columns in the grid
            row.append(0)
        grid.append(row)
    
    for i in range(2):
        grid, game_over = spawn_block(grid)
    
    
    return grid
    
   
def display_grid(grid : list):
    """Renders the grid in a prettier format"""
    
    BAR = ("-" * (6 * 4 + 5))
    
    print(BAR)
    
    for row in grid:
        print_extra_bar()
        for item in row:
            print("|", end="")
            paddings = calculate_paddings(item)
            print(" " * paddings[0], end="")
            if item:
                print(ansi_stitch(item, 0), end="")
            else:
                print(" ", end="")
            print(" " * paddings[1], end="")
        print("|")
        print_extra_bar()
        print(BAR)
              
        
def print_extra_bar():
    for i in range(4):
        print("|" + " " * 6, end="")
    print("|")


def calculate_paddings(item : int) -> list:
    """Calculates the space needed on both sides of the number"""
    
    text = str(item)
    total_space = 6 - len(text)
    padding_1 = total_space//2
    padding_2 = total_space - padding_1
    
    return [padding_1, padding_2]
        
        
def ansi_stitch(item, mode : int) -> str:
    
    FOREGROUND = "38;2;"
    BACKGROUND = "48;2;"
    
    new_string = "\x1b["
    
    if mode == 0:
        new_string += FOREGROUND
    else:
        new_string += BACKGROUND
        
    colour_string = ""
    for colour in COLOUR_PAIRINGS[item]:
        colour_string += str(colour) + ";"
    colour_string = colour_string[0: -1]
    new_string += colour_string
    new_string += "m"
    new_string += str(item)
    new_string += "\x1b[0m"
    
    return new_string
  

def get_save_action():
    valid = False
    while not valid:
        action = input("Enter 'new' to create a new storage file or 'load' to load an existing one. Or type 'x' to cancel.\n> ").strip().lower()
        if action in SAVE_INPUTS:
            valid = True
        else:
            pass
    
    return action
  
  
def save_game(grid : list, turns : int, score : int):
    
    
    action = get_save_action()
    alert = ""
    if action == "new":
        file_name, success = get_file_name("create")
        if success:
            alert = write_save(file_name, grid, [turns, score], alert)
        else:
            alert = "\nSave was not written."
        
    elif action == "load":
        try:
            file_name, success = get_file_name("load")
            if success:
                append_save(file_name, grid, [turns, score], alert)
            else:
                alert = "\nFile name was not given."
        except:
            alert = "\nSave failed. Try creating a new file?"
            
    elif action == "x":
        alert = "\nSave canceled."
        
    if alert == "":
        alert = "Successfully saved! You can access your save from this file: " + file_name
    
        
    return alert
    

def write_save(file_name : str, grid : list, info : list, alert : str) -> str:
    with open(file_name, "w") as save:
        write_info(save, grid, info)
    alert += (f"Save completed! Please access it from your folder, with the name {file_name}.\n" +
    "Feel free to close the project now - your progress is saved.")

    return alert
    
    
def append_save(file_name : str, grid : list, info : list, alert : str):
    with open(file_name, "a") as save:
        write_info(save, grid, info)
    alert += "Your save has been added to the location you added."
    
    return alert


def write_info(save : typing.TextIO, grid : list, info : list):
    save.write("\n\n")
    grid_line = ""
    for row in grid:
        for item in row:
            grid_line += str(item) + " "
    save.write(str(grid_line) + "\n")
    save.write(f"{info[0]} {info[1]}")
        
    
def get_file_name(mode : str) -> tuple[str, bool]:
    CREATE_MESSAGE = "What would you like to name your file? (Type '?' to learn about file naming conventions) - or type 'x' to cancel.\n> "
    LOAD_MESSAGE = "What's the name of your file? (Type 'x' to cancel.)\n> "
    RECOVER_MESSAGE = "Please enter the name of your file that you're recovering data from.\n> "
    valid_name = False
    success = False
    while not valid_name:
        file_name = input(CREATE_MESSAGE if mode == "create" else LOAD_MESSAGE if mode == "load" else RECOVER_MESSAGE).lower().strip()
        
        scoreless_name = ""
        for char in file_name:
            if char != "_":
                scoreless_name += char
        
        if file_name == "?":
            print(FILE_NAMING_GUIDE)
        elif file_name == "x":
            print("Okay - canceling.")
            break
        elif "." in file_name:
            print("Please do not include any filetypes.")
        elif not scoreless_name.isalnum():
            print("Please use a file with only letters in the english alphabet.")
        else:
            try:
                file_name += ".txt"
                valid_name = True
                success = True
            except:
                print("Looks like there was an error handling that file. Please try inputting another name.")
                
    return file_name, success
        
       
def recover_game() -> tuple[dict, str]:
    file_name, success = get_file_name("recover")
    if not success:
        alert = "\nOperation canceled."
    try:
        with open(file_name, 'r') as save:
            initial_contents = save.read().split("\n\n")
            contents = []
            id_counter = 0
            while id_counter < len(initial_contents):
                if not initial_contents[id_counter].strip() == '':
                    contents.append(initial_contents[id_counter])
                id_counter += 1
            if len(contents) > 1:
                print("Looks like there's more than one save in here. Please select which save you'd like to recover.")
                contents, success = choose_saves(contents)
                if success:
                    game_objects, alert = parse_contents(contents)
            else:
                game_objects, alert = parse_contents(contents[0])
    except:
        game_objects = {}
        alert = "\nThere was an error getting your save."
        
        
    if game_objects != {}:
        alert = "\nSuccess! Save data loaded into your current game."
        
    return game_objects, alert
           
        
def parse_contents(contents : str) -> tuple[dict, str]:
    
    alert = ""
    
    items = contents.splitlines()
    if len(items) != 2:
        alert = "The contents are wrong"
        return {}, alert
    grid_data_a = items[0].split(" ")
    grid_data = []
    for value in grid_data_a:
        if not value == '':
            grid_data.append(value)
    
    game_info = items[1].split(" ")
    #remove all empty items in grid_data
    while " " in grid_data:
        grid_data.remove(" ")
    #check if the length is equal to the thing in grid
    if len(grid_data) != 16:
        alert = "\nLength of data is wrong."
        return {}, alert
    #check if the numbers are all valid
    possible_nums = list(COLOUR_PAIRINGS.keys())
    
    possible_nums.remove("˚.⋆꒰১ ໒꒱⋆.˚ 2048 ˚.⋆꒰১ ໒꒱⋆.˚")
    possible_nums.append(0)
    for x in grid_data:
        if x.isnumeric():
            x = int(x)
        if not x in possible_nums:
            alert = "\nFail: Impossible numbers contained"
            return {}, alert
        
    #finally, load data
    grid = []
    number_id = 0
    #go through each row
    for i in range(4):
        row = []
        for x in range(4):
            row.append(int(grid_data[number_id]))
            number_id += 1
        grid.append(row)
        
    #look at turns/score info now
    if len(game_info) == 2:
        try:
            turns = int(game_info[0])
            score = int(game_info[1])
        except:
            alert = "Fail: The form of the turns/score was not numeric."
    else:
        alert = "\nFail: Too many items to parse"
        return {}, alert
    
    if alert == "":
        alert = "Success! Save loaded into your game."
        
    return {"turns": turns, "score": score, "grid": grid}, alert


def choose_saves(contents : list) -> tuple[str, bool]:
    success = True
    i = 0
    container_dict = {}
    for object in contents:
        object = object.strip()
        i += 1
        print("\n")
        print(f"{i}. {object}")
        container_dict[i] = object
    print("\nDisplay complete.")
    valid = False
    while not valid:
        chosen_save = input("Enter the number of the save you'd like to recover. Type 'x' to cancel.\n> ").strip()
        if chosen_save == 'x':
            success = False
            item = ""
            break
        elif not chosen_save.isnumeric():
            print("That's not a number.")
        else:
            i = int(chosen_save)
            try:
                item = container_dict[i]
                success = True
                break
            except:
                print("The index you entered is not in the range of available inputs.")
                
    return item, success
                
    
main()




##THINGS TO WORK ON
#SLIDE LEFT FUNCTION ✅
#MERGE LEFT SELECTION ✅
#SCORE COUNTER ✅
#UP MERGE ✅
#UP SLIDE ✅
#PLAY AGAIN FEATURE INSTEAD OF ENDING PROGRAM ✅
#FILE WRITING SYSTEM TO KEEP TRACK OF OLD SCORE ✅
#ACTUALLY IDK MAYBE I'LL FOLLOW THE OG GAME AND ASSIGN COLOURS TO EACH NUMBER?  ✅
#A PRETTIER END SCREEN 🟠
#? FEATURE TO ALLOW USER TO ACCESS A GUIDE