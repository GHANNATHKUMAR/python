#Dictionary 
#it is also used to store multiuple values , but unlike sets , it stores data key-value pairs 
#we use {} to denote a dictionary , with each item in the format key:value

# currently after python 3.7  python dictionary  , maintain insertion order 
# dictioanries are mutable which means you can , wer can change add or remove in python 
# dictionaries are not allowed duplicate keys but values can be duplicated 
#string-> immutable ,indexing , slicing (for substring) 
#list-> mutable ,( indexing , slicing same like string ), also can change value at index  , methods like append , insert at index , extend like update in dict and set  ,pop , remove etc , reference copy , deep copy and shallow copy , list()
#tuple -> immutable , (indexing and slicing sam elike tupple ), no methods , tuple(), some methods like count , index also it is in string 
#set -> semimutable , no indexing and slicing , but have methods add, update , pop (it can remove any element ), remove , also copy method like direct references , shallow copy and deep copy  , does not maintain any order , in python we can only print value based on direct value like  just below example   , also two sets are equal or not == 

my_set = {"apple", "banana", "cherry"}
for item in my_set:
  print(item) #order can be any 
#also for two sets operations -> difference , discard(element)-> for removing an element  , issubset , isupperset,  ^(used for symmetric difference),m union(|),intersection(&)
#but dictionary currently in python follow insertion order here, it is mutable ..and  dict().. 

d={}
print(type(d)) #dictonary 
d={1,2,3}
print(type(d)) #set
e={1:10}
print(type(e)) #dictonary 
#note that we can access it using key and value pairs 
b={10:100,20:200,30:300}
for i in b:
  print(i) #10 20 30 -> KEYS 
  print(b[i]) #100 200 300  -> VALUES 

#Dictionary methods 
#help(dict)
#clear()
#pop(key)
#popitem() delete at last vala 
#copy() # returns a shallow copy of dict 
#get() returns the value of key , else default like None 
#items() return  a set like object providing a view on the dictionaryt items 
#setdefault(key,value) #if only key provides set None , # set a new kwy value pair in dictioanry 
#dictionary_name.keys() provide all keys  
#dictionary_name.values() provide all values
#a.update(b) where a and b both are  dictionary , all key-value of b goes in a including 
d = {"name": "Alice", "age": 25, "city": "New York"}
print(d.keys())   
# Output: dict_keys(['name', 'age', 'city'])
print(d.values()) 
# Output: dict_values(['Alice', 25, 'New York'])  
print(b[10]) #100 
print(b.get(10)) #100
print(b.items()) #dict_items([(10, 100), (20, 200), (30, 300)]) 
#update 
a={10:100,40:200,30:300}
b={80:400,50:500,60:600}
a.update(b)
print(a) #{10: 100, 40: 200, 30: 300, 80: 400, 50: 500, 60: 600}  

x={30:300}
x[40]=500
print(x) #{30: 300, 40: 500} 
x.setdefault(90,900)
print(x) #{30: 300, 40: 500, 90: 900} 
# If you create a dictionary with duplicate keys (e.g., {"a": 1, "a": 2}), Python will not throw an error. Instead, it processes the entries from left to right, and the last value provided for that key will overwrite any previous ones.
# The last "brand" key overwrites the first one
car = {
  "brand": "Ford",
  "model": "Mustang",
  "brand": "Tesla" 
}
print(car) 
# Output: {'brand': 'Tesla', 'model': 'Mustang'}


#delete key from dictionary -> del dict_name(key) 
#invert dictionary  # if multiple keys have the same value , keep only one of them in the inverted dictioanry . assume that all values are hashable .. 
def invert_dict(d):
  b={}
  for i in d :
    b[d[i]]=i
  return b

#sorting 
#list .sort
#tuple -> sorted(tuple name )-> and store in a list and then print 
#set -> sorted(set) also storein a lsit , no inplace sorted due to unordered 

#sorting of dictionary 
#sort data by keys 
data={'banana':3,'apple':4}
sorted_by_key=dict(sorted(data.items()))
print(sorted_by_key) #{'apple': 4, 'banana': 3} 

data={'banana':3,'apple':4}
sorted_by_key=dict(sorted(data.items(),reverse=True))#descending order 
print(sorted_by_key)

#now sort by values
data={'banana':3,'apple':4}
sorted_by_value=dict(sorted(data.items(),key=lambda item:item[1]))
print(sorted_by_value) #{'banana': 3, 'apple': 4} 

 # in descending order , sorted by values 
data={'banana':3,'apple':4}
sorted_by_value=dict(sorted(data.items(),key=lambda item:item[1],reverse=True))
print(sorted_by_value) # {'apple': 4, 'banana': 3}