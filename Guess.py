import random
Random_num = random.randint(0,101)
while True:

    Guess_num = int(input ("Guess the number : "))
    digits = len(str(abs(Random_num)))
    if digits == 1:
        print("1 digit")

    elif digits == 2:
        print("2 digits")

    elif digits == 3:
        print("3 digits")
        
    if Random_num == Guess_num :
        print ("Yeah!")
        print (f"It's", Random_num, ".")
        break
    
    else :
        print ("WRONG! please try again.")