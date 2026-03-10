# 1. Given a dictionary of students and their favourite colours:
# people={'Arham':'Blue','Lisa':'Yellow',''Vinod:'Purple','Jenny':'Pink'}
# A. Find out how many students are in the list
# B. Change Lisa’s favourite colour
# C. Remove 'Jenny' and her favourite colour
# D. Sort and print students and their favourite colours alphabetically by name


students ={'Arham':'Blue','Lisa':'Yellow','Vinod':'Purple','Jenny':'Pink'}
print(f"students={students}")
print('__'*40)
# A Find out how many students are in the list
for key in students: 
 print(f"keys={key}")
# or 
print(students.keys())
print('__'*40)
# B Change Lisa’s favourite colour
students ={'Arham':'Blue','Lisa':'Yellow','Vinod':'Purple','Jenny':'Pink','Lisa':'grey'}
print(f"changed_students={students}")
# or 
students['Lisa'] ='grey'
print(f"studets=         {students}")

print('__'*40)

# C. Remove 'Jenny' and her favourite colour
students.pop('Jenny')
print(f"popped_students={students}")
print('__'*40)

# D. Sort and print students and their favourite colours alphabetically by name.
def fun():
 students ={'Arham':'Blue','Lisa':'Yellow','Vinod':'Purple','Jenny':'Pink'}
 res= dict(sorted(students.items()))  # sorts by key by default
 print(f"res={res}")
fun()