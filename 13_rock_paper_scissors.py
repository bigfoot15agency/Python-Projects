"""
Rock, Paper, Scissors (vs. Computer)
----------------------------------------
A simple interactive Rock/Paper/Scissors game against the computer. The
computer's move is picked at random by popping an item from a set, and the
winner is determined by the classic rules.

Concepts demonstrated: sets, `.pop()` for pseudo-random selection, string
methods, nested conditionals, exception handling via a custom raised
ValueError.
"""
try:
        computer={"R","P","S"}
        c=computer.pop()
        p=(str(input("\nWhat will you choose?\n(r=Rock,p=Paper,s=Scissor)\n->"))).capitalize()
        if p in ('R','P','S'):
            print(f"The computer chose {c}.")
            
            if p=="R" and c=="S":
                print("You Won!")
                        
                        
                
            elif p=="P" and c=="R":
                print("You Won!")
                        
                        

            elif p=="S" and c=="P":
                print("You Won!")
                        
                        

            elif p==c:
                print("It's a Tie!")
                        
            else:
                print("Sorry! You Lost")
                
                        
  
        elif p not in ('R','P','S'):
            raise ValueError ("You were supposed to enter the input only as 'r','p'or's'.")
    
                        
except Exception as e:
    print(e)
