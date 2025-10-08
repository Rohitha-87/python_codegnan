#s={}
#print(type(s))
#SET ALLOW ONLY HASABALE DATA TYPES
#ALL SET ELEMENTS WE CAN USE AS DICTIONARY KEYS
#SET OPERATIONS
'''->union():it return all elements from sets without duplicates
->intersection():it return all commom elements from sets
->difference():it returns only one set of elemnts
->symmetric difference():it returns all non-common elements from sets
->subset():it checks current set is subset to other set or not
->superset():it check current set is a superset to other set or not
->disjointset(): it checks all sets wheather it have common elements or not
->add(ele):it add elements to set if element not present in set, otherwise nothing
->remove(key):it removes the element from set if element present in set, otherswise "keyerror"
->discard():it removes the element if element present in the set, otherwise nothing
->update(new_set):it updates the new_set of elements in the current set
->pop():it return and removes the element from set
'''
#EXAMPLE SET
'''s={1,2,34,20.25,"Codegnan",(1,2,3),1,2}
print(s)'''
#CREATING EMPTY SET
#S1={}-THIS IS NOT POSIBLE FOR CREATING EMPTY SET
#S2=SET()-THIS IS VALID
'''s=set(map(int, input().split()))
print(s)'''
#SET OPERATIONS
'''s1={1,2, "Hi", "HELLO"}
s2={"python","java"}
print("Union:",s1.union(s2))
print("Intersection:",s1.intersection(s2))
print("Difference:",s1.difference(s2))
print("Symmetric Difference:",s1.symmetric_difference(s2))
print("Subset:",s1.issubset(s2))
print("Superset:",s1.issuperset(s2))
print("Dis Joint set:",s1.isdisjoint(s2))'''
#SET OPERATIONS EXAMPLE2
'''s1={1,2,3,4,6,"Rohitha",20}
s2={4,6,7,8,"codegnan",40}
s3={7,8}
s4={30}
print("Union:",s1.union(s2))
print("Intersection:",s1.intersection(s2))
print("Difference:",s1.difference(s2))
print("Symmetric Difference:",s1.symmetric_difference(s2))
print("Subset:",s3.issubset(s2))
print("Superset:",s2.issuperset(s3))
print("Dis Joint set:",s2.isdisjoint(s4))'''

#SET OPERATIONS USING SYMBOL
'''s1={1,2, 5}
s2={1,3,4,5}
print("union:",s1 | s2)
print("intersection:",s1 & s2)
print("difference:",s1 - s2)
print("symmetric difference:",s1 ^ s2)'''

#add()
#remove()
#discard()
#update()
s1={1,2,3,5,65,43}
s1.add(100)
s1.add(1)
print(s1)
s1.remove(100)
print(s1)
s1.discard(100)
s1.discard(2)
print(s1)
s1.update((1,2,3))
print(s1)



























