######Enumerations########
# students = {
#     "name":"g",
#     "marks":74,
#     "sub":"maths"
# }

# for index, (key, value) in enumerate(students.items()):
#     print(f"{key}:{value}")
    
# marks = {50,78,79,98}  #set
# for index, mark in enumerate(marks):
#     print(index, mark)
# marks.add(80)    
   
# for index, mark in enumerate(marks):
#     print(index, mark)   

students = ["a","vi","ma","ro"]
marks = [80,75,76,98]

for i, mark in enumerate(marks):
    print(f"{students[i]} : {mark}")
    
print(type(enumerate(marks)))    

marks_list = list(enumerate(marks))
print(marks_list)

marks_tuple = tuple(marks)
print(marks_tuple)

# ##enumerates in nested loops#####
# for student_i, stud in enumerate(students, start=1):
#     for mark_i, mark in enumerate(marks, start=1):
#         print(student_i, stud, mark_i, mark)

################## zip ###################

# stud_marks = zip(students, marks)
# print(list(stud_marks))

# city = ["c", "b", "h"] ### in this case of size = 3, zip will map index to index values on each list ignoring the missing index values
# stud_marks_city = zip(students, marks, city)
# print(list(stud_marks_city))

stud_dict = {1 :"a", 2:"b",3:"c",4:"r"}
marks = [80,27,90,78]
print(list(zip(stud_dict, marks))) # this prints keys alone from stud_dict as enumeration works on keys by default.

for key in stud_dict:
    print(key)

# if i want to print stud values also
print(list(zip(stud_dict.values(), marks)))

print(list(zip(stud_dict.items(), marks)))
marks_dict = {1:80,2:27,3:90,4:78}
print(list(zip(stud_dict.items(), marks_dict.items())))

########unziping###################
studs_marks = list(zip(stud_dict.items(), marks_dict.items()))
names, marks = zip(*studs_marks)
print(type(zip(*studs_marks)))
print(names)
print(type(names))
print(marks)
print(type(marks))