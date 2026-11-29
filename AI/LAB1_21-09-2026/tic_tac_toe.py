b = [' '] * 9
wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def show():
    for i in range(0, 9, 3):
        print(f" {b[i]} | {b[i+1]} | {b[i+2]} ")
        if i < 6: print("---+---+---")

def win(p):
    return any(b[x] == b[y] == b[z] == p for x, y, z in wins)

def minimax(is_ai):
    if win('O'): return 1
    if win('X'): return -1
    if ' ' not in b: return 0
    best = -2 if is_ai else 2
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'O' if is_ai else 'X'
            val = minimax(not is_ai)
            b[i] = ' '
            best = max(best, val) if is_ai else min(best, val)
    return best

def ai_move():
    best, move = -2, -1
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'O'
            val = minimax(False)
            b[i] = ' '
            if val > best:
                best, move = val, i
    b[move] = 'O'

show()
while True:
    pos = int(input("\nEnter move (0-8): "))
    if b[pos] != ' ':
        print("Occupied! Try again.")
        continue
    b[pos] = 'X'
    if win('X'):
        show(); print("You (X) Win!"); break
    if ' ' not in b:
        show(); print("Draw!"); break
    ai_move()
    show()
    if win('O'):
        print("AI (O) Wins!"); break
    if ' ' not in b:
        print("Draw!"); break
