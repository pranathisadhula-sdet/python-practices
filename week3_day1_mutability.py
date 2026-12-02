students = ["sanat", "gurav", "ashu"]
stud_copy = students.copy() ### ---> does shallow copy i.e, if we have list object in copying object, then it copies the reference

print(stud_copy)

students.append(['rashmi', 'kavita'])
stud_copy = students.copy() ### ---> does shallow copy i.e, if we have list object in copying object, then it copies the reference

print(stud_copy)
print(students)
##['sanat', 'gurav', 'ashu']
##['sanat', 'gurav', 'ashu', ['rashmi', 'kavita']]

stud_copy[3][0] = 'rashmika'
print(stud_copy)
print(students)
# ['sanat', 'gurav', 'ashu', ['rashmika', 'kavita']]
# ['sanat', 'gurav', 'ashu', ['rashmika', 'kavita']]

# to achieve copy of elemnts instead of reference in such scenarios we use deepcopy

import copy
stud_deep_copy = copy.deepcopy(students)
print(stud_deep_copy)
stud_deep_copy[3][0] = 'rashmi'
print(students)
print(stud_deep_copy)