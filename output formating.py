#OLD STYLE OUTPUT FORMATING - USING COMMA
'''name = "Ravi"
age = 20
print("Name is", name, " and age is", age+5)'''
#MODULO OPERATOR OUTPUT FORMATING
#Acess specifiers
#%d-Integers
#%f-Float
#%s-String
'''Name = "Ravi"
age = 20
print("Name is %s and age is %d"%(Name,age))'''

#Reversing the inputs in the out format gives error
'''Name = "Ravi"
age = 20
print("Name is %s and age is %d"%(age,name))'''

#DOT FORMAT
'''Name = "Ravi"
age = 20
print("Name is {} and age is {}".format(Name,age))
print("Name is {} and age is {}".format(age,Name))
print("Name is {1} and age is {0}".format(Name,age))
print("Name is {1} and age is {0}".format(Name,age+5))'''

#F-FORMAT
#DOT FORMAT
'''name = "Ravi"
age = 20
percentage = 95.2568
print(f"Name is {name} and age is {age} and i have {percentage}")
print(f"Name is {name} and age is {age} and i have {percentage:.2f}")
num = 1
print(f"{num:{5}d}")
print(f"{num:0{5}d}")'''
#eval() function
'''res = eval('52+3')
print(res)
print('52+3')
print(eval('53+3'))'''

           
