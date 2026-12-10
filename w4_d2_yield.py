# def is_even_odd(number):
#     yield number%2 == 0 # true
#     yield number % 2 != 0 # false
    
# result = is_even_odd(6)
# print(result) 

# value = next(result)   
# print(value)

# def numbers(num): 
#     for i in range(1,num): # 2, 4
#         if i % 2 == 0:
#             yield i
        

# even_num = numbers(5) 

# for num in numbers(5) :
#     print(num)    

"""
def read_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.strip()


for line in read_lines("server.log"):
    if "ERROR" in line:
        print(line)
"""
        

def read_line(file_path):
    with open(file_path,  encoding="utf-8") as file:
        for line in file:
            yield line.strip()

for line in read_line('server.log'):
    if "ERROR" in line:
        print(line)            