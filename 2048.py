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
        work_on_action(action)
        print("\033c", end="")
        

def get_action():
    print("Make your move.")
    valid_input = False
    while not valid_input:
        action = input("Type R for right, L for left, U for up, or D for down!\n> ").strip().lower()
        if action in INPUTS:
            return action
        else:
            print("Looks like you didn't enter a valid option. Please try again.")
        
    
def work_on_action(action):
    pass
    
def make_grid():
    grid = []
    #4 rows, 4 columns
    for i in range(4):
        row = []
        for i in range(4):#make columns in the grid
            row.append(0)
        grid.append(row)
    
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