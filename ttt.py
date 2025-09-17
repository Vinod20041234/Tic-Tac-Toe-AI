# Task 2 - Tic Tac Toe AI 

import math

def show(b):
    for i in range(0,9,3):
        print(*[b[j] or j+1 for j in range(i,i+3)], sep=" | ")
        if i<6: print("--+---+--")
    print()

def win(b):
    for x,y,z in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]:
        if b[x] and b[x]==b[y]==b[z]: return b[x]
    return "Draw" if all(b) else None

def minimax(b,t,ai,h):
    w=win(b)
    if w: return 1 if w==ai else -1 if w==h else 0
    scores=[]
    for i in range(9):
        if not b[i]:
            b[i]=t
            scores.append(minimax(b,ai if t==h else h,ai,h))
            b[i]=None
    return max(scores) if t==ai else min(scores)

def best(b,ai,h):
    return max((minimax(b,h,ai,h),i) for i in range(9) if not b[i])[1]

def play():
    b=[None]*9
    h=input("X or O: ").upper(); ai="O" if h=="X" else "X"; turn="X"
    show(b)
    while True:
        if turn==h:
            m=int(input("Move 1-9: "))-1
            if b[m]: print("Taken!"); continue
        else:
            print("AI..."); m=best(b,ai,h)
        b[m]=turn; show(b)
        w=win(b)
        if w: print("Draw!" if w=="Draw" else f"{w} wins!");break
        turn=ai if turn==h else h

play()
