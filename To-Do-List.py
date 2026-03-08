my_list = []

def To_Do():
    print ("Enter what you want To-Do:")
    add = input()
    my_list.append(add)
    print (my_list)
    print ("Do you want to remove something ? (y / n)")
    ask = input().strip().lower()
    while True:
        if ask == "y":
            print (f"Enter what you want remove from your list{my_list}:")
            ask2 = input ()
            if ask2 not in my_list:
                print (f"the To-Do is not in your list {my_list}")
                print ("please enter a To-Do that is in the list:")
                ask2 = input ()
            elif ask2 in my_list:
                my_list.remove(ask2)
                print (f"your list is: {my_list}")
                break
        elif ask == "n":
            print (f"your list is: {my_list}")
            break
        else:
            print("Please enter (y/n).")



To_Do()



while True:
    print ("Do you want to add one more ? (y / n)")
    ask = input().strip().lower()
    if ask == "y":
        To_Do()
    elif ask == "n":
        print (f"your list is: {my_list}")
        break
    else:
        print("Please enter (y/n).")
