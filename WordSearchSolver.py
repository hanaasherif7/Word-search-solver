import random  
import pygame

#list of searched words
WORDS = ['LION', 'TIGER', 'WOLF', 'BEAR', 'ZEBRA']

GRID_SIZE = 10

DIRECTIONS = [
    (0, 1),   # right
    (1, 0),   # down
    (1, 1),   # diagonal down-right
    (-1, 1),  # diagonal up-right
    (0, -1),  # left
    (-1, 0),  # up
    (-1, -1), # diagonal up-left
    (1, -1),  # diagonal down-left
]

def random_letter():
    return random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') 

def make_grid():
    return [[' ' for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

def place_word(grid, word, direction, row, col):
    dr, dc = direction
    for i in range(len(word)):
        r = row + i * dr
        c = col + i * dc
        if r < 0 or r >= GRID_SIZE or c < 0 or c >= GRID_SIZE:
            return False
        if grid[r][c] != ' ' and grid[r][c] != word[i]:
            return False
    for i in range(len(word)):
        r = row + i * dr
        c = col + i * dc
        grid[r][c] = word[i]
    return True

def fill_grid(grid):
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            if grid[i][j] == ' ':
                grid[i][j] = random_letter()
    return grid

def print_grid(grid):
    for row in grid:
        print(' '.join(row))

def main():
    grid = make_grid()

    for word in WORDS:
         
        direction = random.choice(DIRECTIONS)

        placed = False
        for _ in range(100):   
            row = random.randint(0, GRID_SIZE - 1)
            col = random.randint(0, GRID_SIZE - 1)
            if place_word(grid, word, direction, row, col):
                placed = True
                break

    fill_grid(grid)

    for word in WORDS:
        print(word)
    print()

    print_grid(grid)
    return grid 

main()
def dfs(grid,word):
    open_list=[]       
    path=[]
    index=0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col]==word[0]:
                for dx,dy in DIRECTIONS:
                    new_row= row+dx
                    new_col= col+dy
                    if 0<=new_row<GRID_SIZE and 0<=new_col<GRID_SIZE:
                        if grid[new_row][new_col]==word[1]:                    
                            open_list.append((new_row, new_col , 1, [(row,col),(new_row,new_col)],dx,dy))              
    while open_list:
        row,col,index,path,dx,dy = open_list.pop()
        if index == len(word)-1:
            return True ,path     
            
        new_row= dx+ row
        new_col= dy+col
        if 0<= new_row < GRID_SIZE and 0<=new_col < GRID_SIZE:
             if grid[new_row][new_col]==word[index+1]:            
                open_list.append((new_row, new_col , index+1 ,path+[(new_row,new_col)] ,dx , dy))
    return False ,[] 
    
grid=main()                  
print("\nSearching for words...\n")
for word in WORDS:
    result=dfs(grid,word)
    print(result)

#gui
word_colors = {
    "LION": (139 , 0 ,0),# dark red
    "TIGER": (0,100,0),# dark green
    "WOLF": (0,0,255),#blue
    "BEAR":(184,134,11), # DarkgoldenRod
    "ZEBRA": (128 , 0, 128) #purple
}
CELL_SIZE = 50
GRID_WIDTH = GRID_SIZE * CELL_SIZE
GRID_HEIGHT = GRID_SIZE * CELL_SIZE
GRID_X = 270  
GRID_Y = 75   


def draw_grid(screen, grid, font , highlight_cells, word_colors):
    
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            rect = pygame.Rect(                    # make rectangle"grid"
                GRID_X + col * CELL_SIZE,
                GRID_Y + row * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )
            pygame.draw.rect(screen, (105, 105, 105), rect, 2) # color of the grid (gray)
            letter = font.render(grid[row][col], True, (0, 0, 0)) # color of the letter in the grid (BLACK)
            screen.blit(letter, (rect.x + 8, rect.y + 5)) # the place of the letters in the boxes
            if (row, col) in highlight_cells:
                word = highlight_cells[(row,col)] # color each searched word
                color = word_colors.get(word , (0,0,0))
                pygame.draw.rect(screen, color, rect) # make the rectangle
                pygame.draw.rect(screen, (255, 255, 255), rect, 1) #border of the searched words (white)
                letter = font.render(grid[row][col], True, (255, 255, 255)) #letter color after searching words(white)
                screen.blit(letter, (rect.x + 8, rect.y + 5)) # the place of the letters in searched words
                
def run_gui():
    # initialization pygame
    pygame.init() 
    
    screen = pygame.display.set_mode((800, 600))  #make screen tab
    pygame.display.set_caption("Words to Search (; )") #make the text on the searched word list 
    font = pygame.font.SysFont('Verdana ', 32)
    

    #player 
    playerimg = pygame.image.load('f:/Word search solver ai/explore5.png')  #pic in the top right
    player_img = pygame.image.load('f:/Word search solver ai/panda3.png')    #pic in the top left
    playerX = 725  # img1
    playerY = 17   # img2
    def player():
        screen.blit(playerimg,(playerX,playerY))
        screen.blit(player_img,(-17 , -20))

    #title screen
    pygame.display.set_caption("Word Search Solver") #title of the tap
    icon = pygame.image.load("f:/Word search solver ai/detective.png")
    pygame.display.set_icon(icon)

    grid = main()
    highlight_cells = {} # dictionary to make each word by a unique color
    Solve_button = pygame.Rect(75, 400 , 130, 60) # control of the place of the button & its size
    Restart_button= pygame.Rect(75 ,480 , 130 , 60)# button restart

    running = True      #running the pygame
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
         
        if event.type == pygame.MOUSEBUTTONDOWN: # when we click by mouse on solve
            if Solve_button.collidepoint(event.pos): #solve button settings
                highlight_cells.clear()
                for word in WORDS:
                    found, path = dfs(grid, word)
                    if found:
                        for cell in path:
                            highlight_cells[cell] = word
                            
                
            
        if event.type == pygame.MOUSEBUTTONDOWN: #restart button settings
            if Restart_button.collidepoint(event.pos):
                grid = main()   #return new grid
                highlight_cells.clear() #clear the dictionary highlight
                       
        #color of screen
        screen.fill((197, 217, 214))
        
        #write text on the screen
        Font = pygame.font.SysFont("Verdana" , 26) # font settings
        TitleWords = Font.render("Words to search (;", True , (0,0,0)) #draw the text
        screen.blit(TitleWords, (20 ,100 )) #place of the text
        fontt = pygame.font.SysFont("Verdana",36) #font (Title grid) settings
        Title_Grid = fontt.render("**** Hello to our Game (: ****", True ,(220,20,60) ) #draw the text
        screen.blit(Title_Grid ,(110 , 18)) #place of the text
        
        # grid drawing
        draw_grid(screen, grid, font, highlight_cells , word_colors) # reusing function draw_grid
        y_set = 135
        for word in WORDS:
            color = word_colors.get(word ,(255,255,255)) 
            found = word in highlight_cells.values()
            text = f"{word}" # make list of our searched words
            label = font.render(text , True , color) # display the list of the words
            screen.blit(label ,( 80 ,y_set)) # place of the list of words
            y_set += 50  # space between the words which we will search
            
        #Button drawing
        pygame.draw.rect(screen, (0, 0, 128), Solve_button)  # color of the button solve
        sol_text = font.render("Solve", True, (255, 255, 255)) # color of the button text
        screen.blit(sol_text, (Solve_button.x + 20, Solve_button.y + 8)) # place of the text
        pygame.draw.rect(screen , (0, 0, 128) , Restart_button) #color of the button restart
        rst_text = font.render("Restart",True,(255,255, 255 )) #color of the button text
        screen.blit(rst_text,(Restart_button.x +6 , Restart_button.y+8)) # place of the text
        

        player()
        pygame.display.flip()

    pygame.quit()

run_gui()