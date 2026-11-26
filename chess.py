import pyxel

pyxel.init(128, 128, title="Pixel Style Chess Game")
pyxel.mouse(True)# So my coursor is visible in the window   
pyxel.load("chess.pyxres")

board = [
    ['bR', 'bN', 'bB', 'bQ', 'bK', 'bB', 'bN', 'bR'],   
    ['bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP'],     
    [None] * 8,
    [None] * 8,
    [None] * 8,
    [None] * 8,
    ['wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP'],
    ['wR', 'wN', 'wB', 'wQ', 'wK', 'wB', 'wN', 'wR']    
]#Changing this list = moving pieces

SPRITES = {# Lookup table: piece code -> sprite position (u) in the image bank
    "wP": 0,
    "wR": 32,
    "wN": 64,
    "wB": 96,
    "wQ": 128,
    "wK": 160,

    "bP": 16,  
    "bR": 48,    
    "bN": 80,
    "bB": 112,
    "bQ": 144,
    "bK": 176
}

#---Write my game code from here---#
def chessboard(x, y, size):
    for row in range(8):
        for col in range(8):
            pixel_x = x + col * size
            pixel_y = y + row * size
            if (row + col) % 2 == 0:
                color = 11 
            else:
                color = 3
            pyxel.rect(pixel_x, pixel_y, size, size, color)

def draw_piece(row, col, u):
    pixel_x  = col * 16
    pixel_y = row * 16
    pyxel.blt(pixel_x, pixel_y, 0, u, 0, 16, 16, 0)#x, y, bank, u, v, w, h, transparent
    #blt-copies a rectangle of pixels from your drawing onto the screen

#-----------------------------------------------------------------------------#
#---write game code above this update and draw functions---#
def update():
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

    if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):# Left mouse click -> find which square was clicked
        col = pyxel.mouse_x // 16
        row = pyxel.mouse_y // 16
        print(row, col)   
        # pixels -> square: how many full 16-pixel squares fit (// drops the remainder)
        # e.g. mouse_x = 37 -> 37 // 16 = 2 -> column 2

def draw():        
    pyxel.cls(0) # clear screen, fills the whole screen with black color
    chessboard(0, 0, 16)  # Draw the chessboard at position (0, 0) with each square size of 16 pixels
    for row in range(8):
        for col in range(8):
            piece = board[row][col]# what's on this square? (from the board list)
            if piece is not None: # skip empty squares
                draw_piece(row, col, SPRITES[piece]) # row, col, and the sprite number for this piece

#MUST always be the last line of my file, it runs the game loop and calls the update and draw functions    
pyxel.run(update, draw)