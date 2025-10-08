#EMPTY DIcTIONARY REPRASENTATION
'''d={}
d=dict()
d = {1:"A", "A": 1, "Hi":"Hello",(1,2,3):(10,20,30),12.241:10.00}
print(d)'''

#example
#duplicate keys
'''d = {1:"A", "A": 1, "Hi":"Hello",(1,2,3):(10,20,30),12.241:10.00,1:'z'}
print(d)'''


#EXAMPLE
#LIST CANT BE USED AS KEY
'''d = {1:"A", "A": 1, "Hi":"Hello",[1,2,3]:(10,20,30),12.241:10.00,1:'z'}
print(d)'''

#ACESSING VALUES BY PASSING KEYS
'''d = {1:"A", "A": 1, "Hi":"Hello",(1,2,3):(10,20,30),12.241:10.00,1:'z'}
print(d[1])
print(d["A"])
#values update
d[1]="X"
print(d[1])
d['1'] = 'x'
print(d['1'])
print(d)'''

#EMPTY DICTIONARY REPRASENATATION
'''d1={}
d2=dict()
print(type(d1),type(d2))'''

###METHODS
'''-get(key, default)-it returns the values if key is present in dictionary,otherwise default value
-update(dict)-it updates the dictionary with new_dictionary items
-popi(key)-it return and removes the item if key is present in dictionary, otherwise it lasts 'keyerror'
-popitem()-it returns and removes the last item
-keys()-it returns the list of keys
-values()-it returns the list of values
-items()-it returns the list of tuple of key value pairs
-clear()-it removes all items from the dictionary'''
'''
d = {1:"A", "A": 1, "Hi":"Hello",(1,2,3):(10,20,30),12.241:10.00,1:'z'}
print(d.get(1))
print(d.get(10))
print(d.get(10, 'key not present'))
print(d.get(10,0))'''

'''d1={"batch":39, "course":"PFS"}
d2={"course":"JFS", "lang":"java"}
d1.update(d2)
d2.update(d1)
print(d1)
print(d2)'''
#POPITEM(), CLEAR()
'''d = {'batch': 39, 'course': 'PFS', 'lang': 'python'}
print(d.popitem())
print(d.pop('course'))
print(d)
d.clear()
print(d)
print(d.keys())
print(d.values())
print(d.items())'''

d = {'batch': 39, 'course': 'PFS', 'lang': 'python'}
print(list(d.keys())[0])



'''t = (10,20,[1,2,3,4],50)
t[2].append(100)
print(t)'''
































