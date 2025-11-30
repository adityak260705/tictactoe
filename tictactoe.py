
def check_fill(z,a):
    k = " "
    if a != " ":
        print("that block is already filled")
        if a  == "X":
            k = "X"
        elif a == "O":
            k = "O"
    elif a == " ":
        if z%2 == 0:
            k = "X"
        elif z%2 != 0:
            k = "O"
    return k
while True:
    a =" "
    b= " "
    c= " "
    d= " "
    e= " "
    f= " "
    g= " "
    h= " "
    i= " "
    print(f"  {a}  ","|",f"  {b}  ","|",f"  {c}  ")
    print("--------------------")
    print(f"  {d}  ","|",f"  {e}  ","|",f"  {f}  ")
    print("--------------------")
    print(f"  {g}  ","|",f"  {h}  ","|",f"  {i}  ")
    for z in range(9):
        print("RULES:- \n 1. IF you try to fill already filled Boxes your chance will be invalid and will be passed to next person")
        j=int(input("enter block number"))

        if j == 1:
            X = check_fill(z,a)
            a = X
            
        elif j == 2:
            X = check_fill(z,b)
            b = X
            
        elif j == 3:
            X = check_fill(z,c)
            c = X
           
        elif j == 4:
            X = check_fill(z,d)
            d = X
           
        elif j == 5:
            X = check_fill(z,e)
            e = X
           
        elif j == 6:
            X = check_fill(z,f)
            f = X
            
        elif j == 7:
            X = check_fill(z,g)
            g = X
            
        elif j == 8:
            k = check_fill(z,h)
            h = k
            
        elif j == 9:
            X = check_fill(z,i)
            i = X
           
        print(f"  {a}  ","|",f"  {b}  ","|",f"  {c}  ")
        print("--------------------")
        print(f"  {d}  ","|",f"  {e}  ","|",f"  {f}  ")
        print("--------------------")
        print(f"  {g}  ","|",f"  {h}  ","|",f"  {i}  ")
        if a==b==c and a != " "and b != " " and c != " ":
            if z%2==0:
                x = 'X'
            else:
                x = 'O'
            
            print(f"{X} won the game")
            
            t = 1
            
        elif d == e == f  and a != " "and e != " " and f != " ":
            if z%2==0:
                x = 'X'
            else:
                x = 'O'
            
            print(f"{x} won the game")
           
            t = 1
            

        elif g == h == i and g != " "and h != " " and i != " ":
            if z%2==0:
                x = 'X'
            else:
                x = 'O'
            print(f"{X} won the game")
            
            t = 1
            

        elif a == d == g and a != " "and d != " " and g != " ":
            if z%2==0:
                x = 'X'
            else:
                x = 'O'
            
            print(f"{x} won the game")
            
            t = 1
            

        elif b == e == h and b != " " and e != " " and h != " ":
            if z%2==0:
                x = 'X'
            else:
                x = 'O'   
            print(f"{x} won the game")
           
            t = 1
            

        elif c == f == i and c != " "and f != " " and i != " ":
            if z%2==0:
                x = 'X'
            else:
                x = 'O'
            print(f"{X} won the game")
           
            t = 1
            

        elif a == e == i and a != " "and b != " " and c != " ":
            if z%2==0:
                x = 'X'
            else:
                x = 'O'

            print(f"{X} won the game")
            t = 1
            

        elif g == e == c and g != " "and e != " " and c != " ":
            if z%2==0:
                x = 'X'
            else:
                x = 'O'
            print(f"{X} won the game")
            t = 1
        else:
            t = 0    
        if t == 1:
            break
              
        if z == 8 and t == 0:
            print("It's a draw")
        
    s = input("ENTER Y TO CONTINUE AND N TO STOP").upper()
    if s == "Y":
       continue
    elif s== "N":
        break
       



