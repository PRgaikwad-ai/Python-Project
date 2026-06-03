import tkinter as pk
root = pk.Tk()
root.title("Chess Board")
board_size = 600
margin = 80

square_size = board_size//8

canvas_size = board_size + 2*margin

canvas = pk.Canvas(root, width =850, height =850)
canvas.pack()

# Chess Pieces
pieces = [
["\u265C","\u265E","\u265D","\u265B","\u265A","\u265D","\u265E","\u265C"],
["\u265F"]*8,
[""]*8,
[""]*8,
[""]*8,
[""]*8,
["\u2659"]*8,
["\u2656", "\u2658", "\u2657", "\u2655", "\u2654", "\u2657", "\u2658", "\u2656"]
]

selected = None
turn = "white"
message = ""
en_passant = None
game_over = False

white_king_mov = False
white_l_rook_mov = False
white_r_rook_mov = False

black_king_mov = False
black_l_rook_mov= False
black_r_rook_mov= False


def draw_board():
    canvas.delete("all")

    white_check = is_check("white")
    black_check = is_check("black")

    # Square
    color1 = "white"
    color2 = "gray"
    # Chess Board
    for row in range(8):
        for col in range(8):
            x1 = col*square_size + margin
            y1 = row*square_size + margin

            x2 = x1 + square_size
            y2 = y1 + square_size
            if (row + col)%2==0:
                color = color1 
            else:
                color=color2
            Check_square_color = color

            # White king in check
            if white_check and pieces[row][col] == "\u2654":
                Check_square_color = "red"
            # Black king in check
            if black_check and pieces[row][col] == "\u265A":
                Check_square_color = "red"
            canvas.create_rectangle(x1, y1, x2, y2, fill=Check_square_color)
    
    # Coloum identification 
    letter = "abcdefgh"
    for col in range(8):
        x = col*square_size + square_size // 2 + margin
        canvas.create_text(x,board_size + margin + margin // 2 , text=letter[col], font = ("Times New Roman",20)) 

    # Row identification
    for row in range(8):
        y = row*square_size + square_size // 2 + margin
        canvas.create_text(margin//2, y, text=(8-row), font=("Times New Roman ", 20))


    # Fix the position of pieces
    for row in range(8):
        for col in range(8):

            piece = pieces[row][col]

            if piece != "":
                x = col*square_size + square_size //2 + margin
                y = row*square_size + square_size//2 + margin

                canvas.create_text(x, y, text=piece, font = ("Times New Roman", 50))
    canvas.create_text(canvas_size// 2, 40, text=message, fill = "red", font = ("Times New Roman", 30, "bold"))

#check Path
def clear_path(old_row,  old_col, new_row, new_col):
    row_step = 0
    col_step = 0

    if new_row > old_row:
        row_step = 1
    elif new_row < old_row:
        row_step = -1

    if new_col > old_col:
        col_step = 1
    elif new_col < old_col:
        col_step = -1
    
    row = old_row + row_step
    col = old_col + col_step

    while (row, col) != (new_row, new_col):
        if pieces[row][col] != "":
            return False
        
        row +=  row_step
        col += col_step
    return True

def find_king(color):
    king = "\u2654" if color == "white" else "\u265A"
    for row in range(8):
        for col in range(8):
            if pieces[row][col] == king:
                return(row, col)
def is_check(color):
    king_row, king_col = find_king(color)
    
    white_pieces = ["\u2654","\u2655","\u2656","\u2657","\u2658","\u2659"]
    black_pieces = ["\u265A","\u265B","\u265C","\u265D","\u265E","\u265F"]

    enemy_pieces = black_pieces if color == "white" else white_pieces

    # Search every Enemy pieces
    for row in range(8):
        for col in range(8):
            piece = pieces[row][col]
            if piece in enemy_pieces:

                # can enemy can attack king
                if valid_move(piece, row, col, king_row, king_col):
                    return True
    return False

# Valid Move
def valid_move(piece, old_row, old_col, new_row, new_col):
    if old_row == new_row and old_col == new_col:
        return False
    
    target = pieces[new_row][new_col]

    # prevenet capturing own pieces
    white_pieces = ["\u2654", "\u2655", "\u2656", "\u2657", "\u2658", "\u2659"]
    black_pieces = ["\u265A", "\u265B", "\u265C", "\u265D", "\u265E", "\u265F"]

    if piece in white_pieces and target in white_pieces:
        return False
    if piece in black_pieces and target in black_pieces:
        return False
    
    # White Pawn
    if piece == "\u2659":

        # One square forward
        if  old_col == new_col and target == "":
            
            if new_row == old_row - 1:
                return True
            
            if old_row == 6 and new_row ==4 and \
                pieces[5][old_col]=="" and \
                    pieces[4][old_col]=="":
                return True
            
        if abs(new_col -old_col) == 1:
            if new_row == old_row - 1 and  target !="":
                return True
        # En Passant
        if abs(new_col - old_col) == 1 and new_row == old_row -1:
            if target == "" and en_passant is not None:
                moved_piece, fr, fc, tr, tc = en_passant
                if moved_piece == "\u265F":
                    if fr == 1 and tr == 3:
                        if tr == old_row and tc == new_col:
                            return  True
        return False
            
    # Black Pawn
    if piece == "\u265F":

        if  old_col == new_col and target == "":
        
            if new_row == old_row + 1:
                return True
            
            if old_row == 1 and new_row ==3 and \
                pieces[2][old_col]=="" and \
                pieces[3][old_col]=="":
                    return True
        if abs(new_col -old_col) == 1:
            if new_row == old_row + 1 and  target !="":
                return True
            
        # En Passant
        if abs(new_col - old_col) == 1 and new_row == old_row + 1:
            if target == "" and en_passant is not None:
                moved_piece, fr, fc, tr, tc = en_passant
                if moved_piece == "\u2659":
                    if fr == 6 and tr == 4:
                        if tr == old_row and tc == new_col:
                            return  True
        return False
    
    # Rook
    if piece in ["\u2656", "\u265C"]:
        if old_row == new_row or old_col== new_col:
            if clear_path(old_row, old_col, new_row, new_col):
                return True
    # Bishop
    if piece in ["\u2657", "\u265D"]:
        if abs(new_row - old_row)== abs(new_col - old_col):

            if clear_path(old_row, old_col, new_row, new_col):
                return True
    # Knight
    if piece in ["\u2658", "\u265E"]:
        row_diff = abs(new_row-old_row)
        col_diff = abs(new_col-old_col)

        if (row_diff == 2 and col_diff == 1) or \
           (row_diff == 1 and col_diff == 2):
            return True
        
    # Queen
    if piece in ["\u2655", "\u265B"]:
        #Rool move
        if old_row == new_row or old_col == new_col:
            if clear_path(old_row, old_col, new_row, new_col):
                return True
        #Bishop
        if abs(new_row - old_row) == abs(new_col - old_col):
            if clear_path(old_row, old_col, new_row, new_col):
                return True
    
    # King
    if piece in ["\u2654", "\u265A"]:
        # White King Castling
        if piece == "\u2654" and old_row == 7 and old_col == 4:
            # King side castling
            if new_row == 7 and new_col == 6:
                if not white_king_mov and not white_r_rook_mov:
                    if pieces[7][5] == "" and pieces[7][6]=="":
                        return True
            # Queeen side castling
            if new_row == 7 and new_col == 2:
                if not white_king_mov and not white_l_rook_mov:
                    if pieces[7][1] =="" and \
                    pieces[7][2] == "" and \
                    pieces[7][3] == "":
                        return True
                    
        # Black King castling
        if piece == "\u265A" and old_row == 0 and old_col ==4:
            # King side castlling
            if new_row == 0 and new_col == 6:
                if not black_king_mov and not black_r_rook_mov:
                    if pieces[0][5]=="" and pieces[0][6] == "":
                        return True
            # Queen side castling
            if new_row==0 and new_col==2:
                if not black_king_mov and not black_l_rook_mov:
                    if pieces[0][1]=="" and \
                    pieces[0][2]=="" and \
                    pieces[0][3]=="":   
                        return True
        if abs(new_row - old_row)<= 1 and \
           abs(new_col - old_col)<=1:
            return True
        
    return False

def safe_move(piece, old_row, old_col, new_row, new_col):
    captured = pieces[new_row][new_col]

    pieces[new_row][new_col] = piece
    pieces[old_row][old_col] = ""

    color = "white"

    black_pieces = ["\u265A","\u265B","\u265C","\u265D","\u265E","\u265F",]
    if piece in black_pieces:
        color = "black"

    check = is_check(color)

    pieces[old_row][old_col] = piece
    pieces[new_row][new_col] = captured

    # if king still in check -> illegal
    if check:
        return False
    return True

def checkmate(color):

    # First king must be in check
    if not is_check(color):
        return False
    white_pieces = ["\u2654","\u2655","\u2656","\u2657","\u2658","\u2659",]
    black_pieces = ["\u265A","\u265B","\u265C","\u265D","\u265E","\u265F",]

    own_pieces = white_pieces if color == "white" else black_pieces

    # Try every possible move
    for old_row in range(8):
        for  old_col in range(8):
            piece = pieces[old_row][old_col]
            if piece in own_pieces:

                # try moving everywhere
                for new_row in range(8):
                    for new_col in range(8):
                
                        # valid move
                        if valid_move(piece, old_row, old_col, new_row, new_col):
                
                            # safe move
                            if safe_move(piece, old_row, old_col, new_row, new_col):
                
                                # found escape move
                                return False
    # No escape move exists
    return True

def pawn_promotion(row, col, color):
    promotion = pk.Toplevel(root)
    promotion.title("Pawn Promotion")

    # White Pieces
    if color == "white":
        choice = [
            ("\u2655", "Queen"),
            ("\u2656", "Rook"),
            ("\u2657", "Bishop"),
            ("\u2658", "Knight")
        ]
    # Black pieces
    else: 
        choice = [
            ("\u265B", "Queen"),
            ("\u265C", "Rook"),
            ("\u265D", "Bishop"),
            ("\u265E", "Knight")
        ]
        def choose(piece):
            pieces[row][col] = piece
            promotion.destroy()
            draw_board()
        for piece, name in choice:
            button = pk.Button(promotion, text=piece +" "+ name, font = ("Times New Roman", 50), command=lambda p=piece: choose(p))
            button.pack(fill="x")
def clear_message():
    global message
    message = ""
    draw_board()

# Mouse Click
def click(event):
    
    global selected
    global turn
    global message
    global en_passant
    global game_over
    global white_king_mov
    global black_king_mov
    global white_l_rook_mov
    global white_r_rook_mov
    global black_l_rook_mov
    global black_r_rook_mov

    if game_over:
        return
    
    col = (event.x - margin) // square_size
    row = (event.y - margin) // square_size

    if row < 0 or row > 7 or col < 0 or col > 7:
        return
    
    piece = pieces[row][col]

    white_pieces = ["\u2654","\u2655", "\u2656", "\u2657", "\u2658", "\u2659" ]
    black_pieces = ["\u265A","\u265B", "\u265C", "\u265D", "\u265E", "\u265F" ]

    if selected is None:
        # white turn
        if turn == "white":
            if piece in white_pieces:
                selected = (row, col)

        # black turn
        elif turn == "black":
            if piece in black_pieces:
                selected = (row, col)
    
    else:
        
        old_row, old_col = selected
        
        moving_piece = pieces[old_row][old_col]
        
        if valid_move(moving_piece, old_row, old_col, row, col) and \
        safe_move(moving_piece, old_row, old_col, row, col):

            pieces[row][col] = moving_piece
            pieces[old_row][old_col] = ""

            # White pawn promotion
            if moving_piece == "\u2659" and row == 0:
                pawn_promotion(row, col, "white")

            # Black pawn promotion
            if moving_piece == "\u265F" and row == 7:
                pawn_promotion(row, col, "black")

            # Check Detection
            if checkmate("white"):
                message="CHECKMATE! Black wins!"
                game_over = True
            elif is_check("white"):
                message ="White King is in check"
                root.after(10000, clear_message)
            
            if checkmate("black"):
                message = "CHECKMATE! White Wins!"
                game_over = True
            elif is_check("black"):
                message = "Black King is in check"
                root.after(10000, clear_message)

            # Castling Move
            # White King side
            if moving_piece == "\u2654" and old_row == 7 and old_col == 4:
                if row == 7 and col == 6:
                    pieces[7][5] ="\u2656"
                    pieces[7][7] = ""
            # White Queen side
            if moving_piece =="\u2654" and old_row ==7 and old_col == 4:
                if row == 7 and col == 2:
                    pieces[7][3]="\u2656"
                    pieces[7][0]=""
            
            # Black King side
            if moving_piece == "\u265A" and old_row == 0 and old_col == 4:
                if row == 0 and col == 6:
                    pieces[0][5] = "\u265C"
                    pieces[0][7] = ""
            # Black Queen side
            if moving_piece == "\u265A" and old_row == 0 and old_col == 4:
                if row == 0 and col == 2:
                    pieces[0][3] = "\u265C"
                    pieces[0][0] = ""
            
            # White king moved
            if moving_piece == "\u2654":
                white_king_mov = True

            # Black King Move
            if moving_piece == "\u265A":
                black_king_mov = True

            # White Rooks
            if moving_piece == "\u2656":
                if old_row == 7 and old_col ==  0:
                    white_l_rook_mov = True
                if old_row == 7 and old_col == 7:
                    white_r_rook_mov = True

            # Black Rooks
            if moving_piece == "\u265C":
                if old_row == 0 and old_col == 0:
                    black_l_rook_mov = True
                if old_row == 0 and old_col == 7:
                    black_r_rook_mov = True

            # White En Passant capture
            if moving_piece == "\u2659":
                if old_col != col and pieces[row+1][col]== "\u265F":
                    pieces[row + 1][col]= ""
            
            # Black En Passant capture
            if moving_piece == "\u265F":
                if old_col != col and pieces[row - 1][col] == "\u2659":
                    pieces[row - 1][col] = ""
            
            en_passant = (moving_piece, old_row, old_col, row, col)

            if turn == "white":
                turn = "black"
            else:
                turn = "white"
        
        selected = None
        draw_board()
draw_board()
canvas.bind("<Button-1>", click)
root.mainloop()