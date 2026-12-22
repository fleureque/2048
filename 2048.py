def welcome_player():
    x = input("Welcome to 2048! Type anything to start. ")
    print("YAy!")
    grid = make_grid()
    display_grid(grid)
    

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