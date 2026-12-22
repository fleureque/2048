def welcome_player():
    x = input("Welcome to 2048! Type anything to start. ")
    print("YAy!")
    make_grid()
    

def make_grid():
    grid = []
    #4 rows, 4 columns
    for i in range(4):
        row = []
        for i in range(4):#make columns in the grid
            row.append(0)
        grid.append(row)
    
    print(grid)
        
        
    
welcome_player()