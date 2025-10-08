#MAP(fumction, iterable)->it apllys the function on each element in iterable
#->syntax:map(int, input().split())
#to read list of integers
'''l = list(map (int, input().split()))
print(l)'''
#TO READ LIST OF STRINGS FROM THE USER
'''strings = list(map (str, input().split(',')))
print(strings)'''

#LIST METHODS
#append(element)->it add element at the end of the list
#extend(new_list)->for bulk amount of data adding purpose we use extend
'''l = [1,2,3,4]
l.append(10)
print("After Append 10:", l)
l.extend([20,30,40])
print("After extend operation:", l)
l.insert(1,100)
print("after insert operation:", l)
l.insert(20,100)
print("after insert operation:", l)'''


#ELEMENT DELETE METHODS
'''remove(ele)-it removes the first occurence of element in list, otherwise value error
pop(pos)-it removes element at particular position, by default it removes last element
clear()->it removes all elements from the list
l = [1, 2, 20, 10, 3, 4, 10, 20, 30, 40]
print(l)
l.remove(10)
print("after remove operation:", l)
val = l.pop()
val2 = l.pop(2)
print(val, val2, l)
del l[:3]
print(l)
l.clear()'''




#index(ELE)- IT RETURNS POSITION OF ELEMENT , OTHERWISE VALUE ERROR
#count(ELE)- IT RETURNS TOTAL OCCURENCE OF AN ELEMNENT
'''lst = [10,"Hi", "Codegnan", "TechMitra", 10.25,10,10]
ind = lst.index("Codegnan")
print(ind)
#print(lst.index(100))#value error
print(lst.count(10))'''

#sort(reverse)-it sorts the original list in particular order, by default asscending order
'''lst = [1,2,20,3,20,30,4,3,20,50]
lst.sort()
print(lst)'''



#len(), min(). max(), sum()
'''lst = [1,2,20,3,20,30,4,10,40]
print(len(lst), min(lst), max(lst),sum(lst))

list=["code","Codegnan","python","java"]
print(len(list),min(list),max(list))'''



































