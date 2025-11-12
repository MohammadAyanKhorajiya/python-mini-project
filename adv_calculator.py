HISTORY_FILE = "history.txt"
# In short, file handling is used in this project.

def show_history():
    file = open(HISTORY_FILE,'r')
    line = file.readlines()
    if len(line) == 0:
        print("No history found!")
    else:
        for line in reversed(line):
            print(line.strip())
    file.close()
# This function is only used to display the history.
# Yes, and its code should be understood line by line.
# And then, if the file has any content, it will be displayed. 



def clear_history():
    file = open(HISTORY_FILE,'w')
    file.close()
    print("history cleared!")
    # with open(HISTORY_FILE, 'w') as file:
    # pass
    # both are same
# aa function je history hase ene hav clear karse means ke "W" thi 
# overwrite karine clear karse 

# def save_to_history(equation, result):
#     file = open(HISTORY_FILE, "a")
#     file.write(equation + " = " + str(result) + "\n")
#     file.close()

def save_to_history(equation, result):
    with open(HISTORY_FILE, "a") as file:
        file.write(equation + " = " + str(result) + "\n")


# now this in fuction depend on user input and decision and decison making
def calculate(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print("invalid input, use formate: number operator(e,g 6 + 6)")
        return
    
    num1 = float(parts[0])
    op = parts[1]
    num2 = float(parts[2])

    if op == "+":
        result = num1 + num2

    elif op == "-":
        result = num1 - num2

    elif op == "*":
        result = num1 * num2

    elif op == "%":
        result = num1 % num2

    elif op == "/":
        if num2 == 0:
            print("you can not divide by zero ")
            return
        result = num1 / num2
    
    else:
        print("invalid opeator, use only these operator +,-,*,/ ")

    if int(result) == result:
        result = int(result)
    print("result: ", result)

    save_to_history(user_input,result)


    def main():
        print("--- Simple calculator ---")
        print("enter simple calculation (+,-,*,/)")
        if user_input =="exit":
            print("good bye")
        
        elif user_input == "history":
            show_history()

        elif user_input == "clear":
            clear_history()
        
        else:
            calculate(user_input)
    main()


