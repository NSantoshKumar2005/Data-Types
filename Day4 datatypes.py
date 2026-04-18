'''mutable data type :
---------------------------
-->I can modify directly on the variable in which the data type have taken
eg:
---     list,dict

immutable:
--------------
-->Where can not be modified directly on the variable asssign to th data type.
eg:
--   int,string

integer or int
-----------------
-->Storing number or digit in the variable is called int
Float
-------
-->storing decimal value in the variable is called float
num2=89.67

indexing:
------------
-->This is used to get the particular a substring,item from string,list and tuple by calling
the index position number.
syntax:
---------
variable_name[index_position]

concatenation:
------------------
concatenation add the string,tiple,list.

string or str:
--------------
-->String is collection of character that are enclosed in ' ', " ", ''' '''
-->It is immutable data type
'''
any=",.@T9"
print(any)

'''
methods:
------------
replace():
------------
-->This methods is used to replace or change old string with new string.
syntax:
----------
variable_name.replace("Old String","New String")

split():
-------
-->This method is used separate the string using a substring and it will split into list such as  before the substring is one index and after the substring is another string
syntax:

strip():
--------
-->This method is used to remove from 1 st index position or from last index position

join:
-----
-->
syntax: print(" ".join(any))

lower:
-------
syntax: var.lower()

upper:
---------
syntax: var.upper()



            
'''

any="Python is a Programming Language"
print(any.replace("is","Is"))
print(any)
print(any[9])

str=int(input())
print(f"{str} given")

var="naMe"
print(var.lower())



