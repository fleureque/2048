import random

INPUTS = ["u", "d", "r", "l"]

def welcome_player():
    x = input("Welcome to 2048! Type anything to start.\n> ")
    print("YAy!")
    grid = make_grid()
    main_loop(grid)
    

def main_loop(grid):
    game = True
    while game:
        display_grid(grid)
        action = get_action()
        grid = work_on_action(action, grid)
        #print("\033c", end="")
        if grid == None:
            print("Oops! The board is full now. Game over.")
            game = False
        

def get_action():
    print("Make your move.")
    valid_input = False
    while not valid_input:
        action = input("Type R for right, L for left, U for up, or D for down!\n> ").strip().lower()
        if action in INPUTS:
            return action
        else:
            print("Looks like you didn't enter a valid option. Please try again.")
        
    
def work_on_action(action, grid):
    if action == "r":
        for row in grid:
            for item in row:
                pass
    elif action == "l":
        pass
    elif action == "u":
        pass
    else: #(action == "d")
        pass
    
    return grid
    
    
def spawn_block(grid):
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
    
    print(available_positions)
    
    if available_positions:
        game_over = False
        random_position = random.choice(available_positions)
        print("i" + str(random_position))
        grid[random_position[0] - 1][random_position[1] - 1] = number
        game_over = False
    else:
        game_over = True
    
    return grid, game_over
    
    
    
def make_grid():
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
    
    
def display_grid(grid):
    print("-" * (6 * 4 + 5))
    for row in grid:
        for item in row:
            print("|", end="")
            paddings = calculate_paddings(item)
            print(" " * paddings[0], end="")
            print(item, end="")
            print(" " * paddings[1], end="")
            
        print("|")
        print("-" * (6 * 4 + 5))
        
        

def calculate_paddings(item):
    item = str(item)
    total_space = 6 - len(item)
    padding_1 = total_space//2
    padding_2 = total_space - padding_1
    
    return [padding_1, padding_2]
        
welcome_player()