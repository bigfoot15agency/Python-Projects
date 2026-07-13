"""
Secret Code Cipher (Encoder / Decoder)
------------------------------------------
A small custom text cipher with two functions:
  - secret_code():   scrambles a word by moving its first letter to the end
                      and padding it with random-ish letters pulled from a
                      set, then reverses the whole thing.
  - secret_decode():  reverses the scrambling process above.

An interactive menu loop lets the user choose to Code, Decode, or Quit.

Concepts demonstrated: string/list manipulation, sets, try/except,
custom exceptions, interactive CLI loops.
"""
def secret_code(n):
    try:
        if len(n)>3:
            # n=(str(n[0:len(n)]))  # alternative approach that was considered, not used
            n=list(n)
            a={'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'}
            n.insert(len(n),n[0])
            n.remove(n[0])
            n.insert(0,a.pop())
            n.insert(0,a.pop())
            n.insert(0,a.pop())
            n.insert(len(n),a.pop())
            n.insert(len(n),a.pop())
            n.insert(len(n),a.pop())
            n.reverse()
            print("".join(n))
        elif len(n)<=3:
            n=n[::-1]
            print(n)
    except Exception as e:
        print(f"Error : {e}")


def secret_decode(n):
    if len(n)>3:
        n=str(n)
        n=n[3 : -3]
        n=n[::-1]
        x=n[:-1]
        n=n.replace(n[:-1],"")# n.discard(n[:-2]) -- not valid on a string, kept from the original draft
        n=n+x
        print(n)
    elif len(n)<=3:
        print(n[::-1])
    else:
        raise IndexError("Hehehehehehehehehehehehehehehehehehehe!")

for i in "rakshit":
    ask=input("Type 'Code' , 'Decode' or 'Quit' : ")
    
    if ask.lower()=="code":
        n=(input("Enter the word for secret coding : "))
        secret_code(n)
        
    elif ask.lower()=="decode":
        n=input("Enter to decode : ")
        if len(n)>10:    
            secret_decode(n)
        elif len(n)<=10:
            
            break

    elif ask.lower()=='quit':
        print('The program ended.')
        break

    else :
        print("You were supposed to answer as 'code' or 'decode' or 'quit'.")
