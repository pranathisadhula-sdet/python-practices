def personalInfo():
    name = input("enter name :")
    age = input("enter age :")
    city = input("enter city :")
    print(f"Hi, I am {name}, I am {age} yrs old and live in {city}")


#######################################


def age_error():
    try:
        age = int(input("enter age :"))
        if age >= 0:
            print(age + 1)
        else:
            print("Age cannot be negative")
    except ValueError:
        print("Please enter a whole number")


#################################################
def bill_cal():
    price = float(input("enter price :"))
    qnty = int(input("enter qnty :"))

    print("total :", price * qnty)


#################################################
def temp_conv():
    try:
        input = input("enter temp in celsius :")
        tempC = int(input)
        tempF = int(tempC * 9 / 5 + 32)
        print(tempF)
    except ValueError:
        print(f"entered value, {input} cannot be converted to Fahrenheit")


#################################################
def data_type():
    intValue = int(input("enter int value :"))
    print(intValue, type(intValue))
    floatValue = float(input("enter float value :"))
    print(floatValue, type(floatValue))
    stringValue = input("enter string value :")
    print(stringValue, type(stringValue))
    boolValue = bool(input("enter bool value :"))
    print(boolValue, type(boolValue))


#################################################
def pos_neg_zero():
    input = int(input("enter a num :"))
    print("positive" if input > 0 else "negetive" if input < 0 else "zero")


#################################################
def even_odd_starts():
    try:
        input = int(input("enter a num in range of 1 to 20 :"))
        print(
            "Out of Range"
            if input < 1 and input > 20
            else "even" if input % 2 == 0 else "odd"
        )
        stars = input * "*"
        print(stars)
    except ValueError:
        print("enter an integer")


#################################################
def compare():
    num1 = int(input("enter num 1 :"))
    num2 = int(input("enter num 2 :"))
    print(num1 if num1 > num2 else num2 if num2 > num1 else "both are equal")


#################################################
def passfail_terninary():
    score = int(input("enter score :"))
    print("Pass" if score >= 40 else "fail")


#################################################
def grade_cal():
    score = int(input("enter score :"))
    if score >= 90 and score <= 100:
        print("A")
    elif score >= 75 and score < 90:
        print("B")
    elif score >= 60 and score < 75:
        print("C")
    elif score >= 40 and score < 60:
        print("D")
    elif score >= 0 and score < 40:
        print("F")
    else:
        print("invalid score")


#################################################
def calculator():
    try:
        num1 = int(input("enter num 1 :"))
        num2 = int(input("enter num 2 :"))
        oper = input("enter an operator :")
        match oper:
            case mul if oper == "*":
                print(num1 * num2)
            case div if oper == "/":
                print(num1 / num2)
            case add if oper == "+":
                print(num1 + num2)
            case sub if oper == "-":
                print(num1 - num2)
            case _:
                print("unsupported operator")
    except ValueError:
        print("enter valid numbers to calcuate")
    except ZeroDivisionError:
        print("enter a number greater than 0 to perform division")


#################################################
def day_of_week():
    day = int(input("enter a day :"))

    match day:
        case 1:
            print("Monday")
        case 2:
            print("Tuesday")
        case 3:
            print("Wednesday")
        case 4:
            print("Thursday")
        case 5:
            print("Friday")
        case 6:
            print("Saturday")
        case 7:
            print("Sunday")
        case _:
            print("Invalid day")


#################################################
def name_cleanup():
    name = input("enter name :")
    print("[" + name + "]")
    print(name.strip().capitalize())
    print(name.strip().title())


#################################################
def slicing():
    try:
        word = "python"
        len = len(word)
        print(word[0:3])
        print(word[len - 3 : len])
        for start in range(0, len, 2):  # range(start, stop, step)
            print(word[start])
        print(word[::2])  # word[start:stop:step]
        for last in range(len - 1, -1, -1):
            print(word[last])
        print(word[::-1])
        print(word[::-2])
        print(word[::-3])
        print(word[::1])
        print(word[::3])
    except Exception as e:
        print("enter a word with atleast 6 chars")
        print(e)


#################################################
def ispolindrom():
    word = input("enter a word :")
    clean_word = word.strip().lower()
    rev_word = clean_word[::-1]
    print("Polindrom" if clean_word == rev_word else "not a polindrom")


#################################################
def char_count():
    sentence = input("enter a sentence :").lower()
    char = input("enter char :").lower()
    lenS = len(
        sentence
    )  # when used len = len(sentence) --> throws exp TypeError: 'int' object is not callable
    str = sentence.replace(char, "")
    lenStr = len(str)
    occ = lenS - lenStr
    print(occ)


##################Replace text###############################
def replace_txt():
    sentence = input("enter a sentence :")
    replace_txt = input("enter text to replace :")
    replacement = input("enter replacement :")
    str = sentence.replace(replace_txt, replacement)
    print(str)


###################Check a filename##############################
def file_type():
    file = input("enter fileName :").lower()
    file_type = file.split(".")[1]
    match file_type:
        case py if file_type == "py":
            print("Python file")
        case txt if file_type == "txt":
            print("text file")
        case csv if file_type == "csv":
            print("csv file")
        case _:
            print("unknown file")


###################Username validator##############################
def validate_username():
    username = input("enter username :")
    lenU = len(username)
    isStartL = username[0].isalpha()
    isLN = True
    for i in range(0, lenU):
        if not username[i].isalnum():
            isLN = False
            break

    print(
        "Valid username"
        if lenU in range(5, 16) and isStartL and isLN
        else "invalid username"
    )


###################Receipt generator##############################
def gen_receipt():
    try:
        item = input("enter itemname :").capitalize().strip()
        price = int(input("enter price :"))
        qnty = int(input("enter qnty :"))
        code = input("enter coupon :")
        delivery = 0
        discount = 0
        total = 0
        if price <= 0 or qnty <= 0:
                raise ValueError

        sub_total = price * qnty
        print(sub_total)
        if code.lower() == "save10":
                discount = sub_total * 10 /100
                print(discount) 
        total_after_discount = sub_total - discount
        print(total_after_discount)
        if total_after_discount < 500:
                delivery = 50
        final_total = total_after_discount + delivery
        print(final_total)
        print(30 * "-")
        print("SUBTOTAL", end="")
        print(5*" ", end="")
        print("DISCOUNT", end="")
        print(5*" ", end="")
        print("Delivery", end="")
        print(5*" ", end="")
        print("Final_total", end="")
        print(5*" ")
        print(sub_total, end="")
        print(5*" ", end="")
        print(discount, end="")
        print(5*" ", end="")
        print(delivery, end="")
        print(5*" ", end="")
        print(final_total, end="")
        print(5*" ")
        print(30 * "-")
                
        
    except ValueError:
        print("enter valid num values for price and quantity")




gen_receipt()