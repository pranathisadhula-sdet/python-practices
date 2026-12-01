num = 10
#print(num)

num = "ten"
#print(num)

num = 10
#print(type(num))

num = "ten"
#print(type(num))


#Day3 -- 22-11-2026

string = "            aHi, my name is pranathia         "
#print("["+string.lstrip()+"]")
#print("["+string.rstrip()+"]")
#print("["+string.strip()+"]")
#print(string.lower())
#print(string.upper())
string = "aHi, my name is pranathia"
#print("["+string.lstrip('a')+"]")
#print("["+string.rstrip('a')+"]")
#print("["+string.strip('a')+"]")

food="Masala chai Is Is expensive"
#print(food)
#print(food.replace("Is","is"))
#print(food.replace("Is","is", 1))
#print(food.replace("Is","is", 2))

fav_lang = "I love java. Java is powerful"
#print(fav_lang.find("powerful"))
#print(fav_lang[fav_lang.find("powerful"):])
fav_lang = "I love java. Java is powerful. Java is also easy"
#print("["+fav_lang[fav_lang.find("powerful"):len("powerful")]+"]")
#print("["+fav_lang[fav_lang.find("powerful"):fav_lang.find("powerful")+len("powerful")]+"]")

powerful_index = fav_lang.find("powerful")
#print("["+fav_lang[powerful_index:powerful_index+len("powerful")]+"]")

powerful_index = fav_lang.index("powerful")
#print("["+fav_lang[powerful_index:powerful_index+len("powerful")]+"]")

#print(fav_lang.find("c++")) #--> this gives -1 index if not found
##print(fav_lang.index("c++")) # --> this throws the exception ValueError: substring not found


# age = int(input("enter your age :"))
# salary = age * 5

# price = float(input("enter the price:"))

# total_quantity = 5
# #print("total is ", price * total_quantity)

# #phone : str | None 

# write a function that returns True if value is greater than 200 else it returns a string saying Value too small

def returntrue(value) -> str | bool:
    if int(value) > 200:
        return True
    else:
        return "value is too small"
    

##print(returntrue(input("enter value :")))

def returntrueterninaryop(value) -> str | bool:
    #return int(value) > 200 ? True : "value is too small" --> java equivalnt syntax(cond ? a : b)
    return True if int(value) > 200 else  "value is too small" # --> python syntax( a if cond else b)
         
#print(returntrueterninaryop(input("enter value :")))  

def results(value):
    return "Distinction" if int(value) >= 75 else  "pass" if int(value) >= 40 else "fail" 

#print(results(input("enter marks :")))

#switch case --> match case

day = int(input("enter a day :"))

match day:
    case 1:
        print("Monday")
    case 2:
        print("Monday")   
    case 3:
        print("Monday")           
    case _:
        print("someother day")           


match day:
    case 1 | 2| 3 | 4| 5:
        print("Weekdays")
    case 6|7:
        print("Weekend")   
    case _:
        print("Invalid day")           
 

match day:
    case d if d < 5:
        print("Weekday")
    case d if d > 5 and d <=7:
        print("Weekend")   
    case _:
        print("Invalid day")            

match day:
    case d if d < 5:
        print("Weekday")
    case e if e > 5 and e <=7:
        print("Weekend")   
    case _:
        print("Invalid day")         