master_pwd = input("what is the master passsword ? ")

def view():
    pass

def add():
    name = input("account name: ")
    pwd = input("password: ")

    # file = open("password.txt",'a') 
    # file.close()
    #  --- in this method we can manually close and below method automatically close this diffrence between these both file  
    with open('password.txt','a') as f:
        f.write(name + " "+ pwd)

while True:

    mode = input("would you like to add a new password or view exsting ones ?(view ,add) , press q to quite()".lower())
    if mode == "q":
        # quit()
        break
    elif mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("invalid mode ")
        continue  
