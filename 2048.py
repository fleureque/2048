import random

INPUTS = ["u", "d", "r", "l"]

def welcome_player():
    x = input("Welcome to 2048! Type anything to start.\n> ")
    print("YAy!")
    grid = make_grid()
    main_loop(grid)
    

def main_loop(grid):
    game_over = False
    while not game_over:
        display_grid(grid)
        action = get_action()
        grid = work_on_action(action, grid)
        grid, game_over = spawn_block(grid)
        #print("\033c", end="")
        if game_over:
            print("Oops! The board is full now. Game over.")
            break
        
        
def check_loc(grid, new_location, comparable):
    #need to check if same number or if it's empty, as it needs to move up. 
    #Iterate through until no more changes can be made?
    #so repeat until doesn't work anymore.
    #ie for going left:
    #step 0: go to rightermost top column
    #step 1:If != 0, store the number in 'a'
    #if == 0, skip to step x
    #step 2: go left by 1 spot, check if number is equal to a, and if so, clear first location and then multiply self by 2
    #step 3: move left again and repeat. move onto step 4 once the leftmost column is reached (use 'while column > 1')
    #step 4: move down a row (row counter += 1)
    
    #theres 2 cases that you need to consider. 1 is that the next coord is empty, so then you need to set it to 0. 
    # the second case is that the next coord is the same as the current coordinate.
    if grid[new_location[0]][new_location[1]] == comparable:
        return True
    else:
        return False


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
    
    
    
    if action == "l":
        first_loc = [0, 3]#starting coordinate
        second_loc = [0, 0]
                
        while True:
            print("run")
            if first_loc[1] == 0 and first_loc[0] < 3:
                print("new row needs to start")
                first_loc[0] += 1
                first_loc[1] = 3
            elif first_loc[1] == 0 and first_loc[0] == 3:
                print("ending")
                break
            first_num = grid[first_loc[0]][first_loc[1]]
            second_loc[0], second_loc[1] = first_loc[0], first_loc[1] - 1
            second_num = grid[second_loc[0]][second_loc[1]]
            
                
            print(second_loc)
            if first_num != 0:
    
                if first_num == second_num:
                    grid[first_loc[0]][first_loc[1]] = 0
                    grid[second_loc[0]][second_loc[1]] *= 2
            
            first_loc[0], first_loc[1] = second_loc[0], second_loc[1]
        
        
            
    elif action == "r":
        
        #needs to go from right to left and swap first loc and second loc's comparison
        #so actually you go from right to left.
        #top row: look at the rightermost at the top, then select that as first pos.
        #second pos is the one next to it.
        #and you check if first pos is filled. if so and if numbers are the same then merge into first pos.
        
        
        
        
        first_loc = [0, 3]
        second_loc = [0, 0]
        while True:
            print("run")
            if first_loc[1] == 0 and first_loc[0] < 3:
                print("new row needs to start")
                first_loc[0] += 1
                first_loc[1] = 3
            elif first_loc[1] == 0 and first_loc[0] == 3:
                print("ending")
                break
            
            second_loc[0], second_loc[1] = first_loc[0], first_loc[1] - 1
            first_num = get_num(first_loc, grid)
            second_num = get_num(second_loc, grid)
            
            print(first_loc)
            
            if first_num:
                if first_num == second_num:
                    grid = change_grid(second_loc, first_loc, grid)
            #now need to select the new locations, so???
            #uh, the first loc needs to move left by one.
            first_loc[0], first_loc[1] = second_loc[0], second_loc[1]
            
            
            
            
            #first loc is the one on the right.
            #second loc is the one on the left. the right one is the one that needs to be merged into, so every time you merge into first loc.
        
        
        """first_loc = [0, 0]
        second_loc = [0, 0]
        
        while True:
            print("run")
            if first_loc[1] == 3 and first_loc[0] < 3:
                print("new row needs to start")
                first_loc[0] += 1
                first_loc[1] = 0
            elif first_loc[1] == 3 and first_loc[0] == 3:
                print("ending")
                break
            first_num = grid[first_loc[0]][first_loc[1]]
            second_loc[0], second_loc[1] = first_loc[0], first_loc[1] + 1
            second_num = grid[second_loc[0]][second_loc[1]]
            
                
            print(second_loc)
            if first_num != 0:
    
                if first_num == second_num:
                    grid[first_loc[0]][first_loc[1]] = 0
                    grid[second_loc[0]][second_loc[1]] *= 2
            
            first_loc[0], first_loc[1] = second_loc[0], second_loc[1]"""
                
            
            
            
        
        #second_loc = [0, 1]
        #if grid[first_loc[0]][first_loc[1]] != 0:
        #if grid[first_loc[0]][first_loc[1]] == grid[second_loc[0]][second_loc[1]]:
        #grid[first_loc[0]][first_loc[1]] = 0
        #grid[second_loc[0]][second_loc[1]] *= 2
        #else: 
        #pass
        #if second_loc[1] < 3:
            ##this is for if theres no new row
            #first_loc[0], first_loc[1] = second_loc[0], second_loc[1]
            #second_loc[1] += 1
        #else:
            ##this is for a new row
            #first_loc[1] = 0 - resets the column back to first index
            #first_loc[0] += 1, adds 1 to the row counter
            #second_loc[0], second_loc[1] = first_loc[0], first_loc[1] + 1, makes the second location to count 1 right of the first
        #now need to figure out how to universalise it


    elif action == "u":
        first_loc = [3, 0]
    elif action == "d":
        first_loc = [0, 0]
        
    
                
    
    return grid
  
  
def get_num(loc, grid) -> int:
    num = grid[loc[0]][loc[1]]
    return num


def change_grid(empty_loc, fill_loc, grid) -> list:
    grid[empty_loc[0]][empty_loc[1]] = 0
    grid[fill_loc[0]][fill_loc[1]] *= 2
    return grid

  
def slide_nums_right(grid):
    pass
    #first location is column rightermost position - 1
    #second_location = first_location, but with column + 1
    #then if (not second_number and first number), swap second and first number
    #move first location down one and second number too
    #repeat until there can be no more shuffle
    #move down a row
    
    
    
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
    
    
    if available_positions:
        game_over = False
        random_position = random.choice(available_positions)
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


#ok so for the swipe!
#consider going right.
#first. implement the merging if the two numbers are the same.
#
#first_loc = [0, 0]
#second_loc = [0, 1]
#if grid[first_loc[0]][first_loc[1]] != 0:
#if grid[first_loc[0]][first_loc[1]] == grid[second_loc[0]][second_loc[1]]:
#grid[first_loc[0]][first_loc[1]] = 0
#grid[second_loc[0]][second_loc[1]] *= 2
#else: 
#pass
#if second_loc[1] < 3:
    ##this is for if theres no new row
    #first_loc[0], first_loc[1] = second_loc[0], second_loc[1]
    #second_loc[1] += 1
#else:
    ##this is for a new row
    #first_loc[1] = 0 - resets the column back to first index
    #first_loc[0] += 1, adds 1 to the row counter
    #second_loc[0], second_loc[1] = first_loc[0], first_loc[1] + 1, makes the second location to count 1 right of the first
#now need to figure out how to universalise it

