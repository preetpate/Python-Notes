# PYTHON

# TWO types of language 
# 1 interpreted language 
# 2 compiled language

# python is interpreted language 
# interpreted means code line by line run karta he 

# complied language code ko ek sath excute karta he 

# is use for comment in python

# doc string 
# multi line comments are not avialble in python but doc string is achived
""" Hello Friends my name is preet patel"""

# variable 
# variable is container that stores a value in memory so you can reuse or change it later.

# don't use these
# you can not use numbers at starting in variable
# you can not use space in variable 
# you should not use spacial charcters in variable  

# preet = 'Data Science'

# preetPatel = "Data Science"       # camel case

# PreetPatel = "Data Science"       # pascal case

# preet_patel = "Data Science"      # snake case


# variable are store data types in python

# what is data type in python
# data types are the things we store in varibles and it defines what data types variable are.
# python hase built-in data types for diffrent kinds of data.

# Data types 
# NUmbers :- Int,Float,complex
# String
# Boolean 

# INTEGER
# a = 18
# b = -11

# print(type(a))      # <class 'int'>
# print(type(b))      # <class 'int'>

# 22/7 it's fraction value 
# 12/3 yeh float he kyoki koi bhi value p/q ke form me hogi toh bhi ans float hi aayega 

# FLOAT
# a = 17.40
# print(type(a))        # <class 'float'>

# b = 12/4
# print(type(b))        # <class 'float'>

# COMPLEX
# Sirf (j) hi use kar sakte ho
# complex ek built-in data type he, joh complex number ko store karne me use hota he 
# a = 12j

# print(type(a))         # <class 'complex'>

# STRING
# This is used to store anything in python, literally anything that are available on your keyword.
# [' '] our [" "] dono aap use kar sakte ho 

# st = 'Preet patel 1811'

# print(type(st))        # <class 'str'>

# BOOLEAN
# this is the data type which will and always give the result or true and false.

# a = True
# print(type(a))         #   <class 'bool'>



""" String """
# the string take more space than other data types like int, float etc.
# UNICODE
# charcter to unicode

# a = 'A'
# print(ord(a))      # 65

# b = 'a'
# print(ord(b))      # 97

# # unicode to charcter

# a = 98
# print(chr(a))      # b

# b = 65
# print(chr(b))      # A

# STRING INDEXING 
# indexing starting from 0 and goes till the number of charcters you have

# a = 'Data Science'
# print(a[1])      # a

# b = 'Preet Patel'
# print(b[4])      # t
# if menhe name preet liya or indexing 5 lagai toh error aayegi

# nagative indexing 
# a = "Data science"
# print(a[-2])    # c

# b = 'Data'
# print(b[-4])    # D

# both indexing in one line, multiline indexing kar sakte he  

# a = 'preet patel'
# print(a[-1], a[2])     # l , e

# b = 'Data science course'
# print(a[3],a[-4],a[8],a[-9])     # e a t e


#  STRING SLICING
# [start : stop : step]
# slice 1 stem kam jata he , means menhe name liye preet , 1 set 4 tak likhu toh ans [ree] aayega 1 stem kam jayega 

# a = 'My name is preet patel'
# print(a[1:9:2])    # ynm

# b = "Preet patel"
# print(b[3:5])    # et  

# c = 'I am learning data science'
# print(c[:12:2])    # Ia eri

# d = "Preet patel"
# print(d[::-1])     # letap teerP

# e = 'data science'
# print(e[5::-2])     # saa

# f = 'pragati leaning DA'
# print(f[14:8:-1])    # gninae

# g = 'data science'
# print(g[8:2:-2])   # ec

# h = 'preet patel'
# print(h[8:2:-2])    # tpt

# i = 'pragati is inteligent girl'
# print(i[15:2:-1])     # letni si itag


# TYPE CONVERSION
# INT()
# FLOAT()
# STR()
# BOOL()

# a = 12
# print(type(a))     # <class 'int'>

# a = 12
# a = str(a)
# print(type(a))     # <class 'str'>


# a = "12"
# print(type(a))       # <class 'str'>

# a = "18"
# a = int(a)
# print(type(a))       # <class 'int'>


# a = 2.14
# print(type(a))       # <class 'float'>

# a = 3.14
# a = bool(a)
# print(type(a))         # <class 'bool'>


# a = True
# print(type(a))        # <class 'bool'>

# a = True
# a = float(a)
# print(type(a))        # <class 'float'>


# 7 false value in bool
# False , 0 , 0.0 , " " , () , {} , []

# a = 15
# print(bool(a))       # True

# b = -21
# print(bool(b))       # True

# c = 0
# print(bool(c))       # False

# d = {}
# print(bool(d))        # False


# There are two types of type conversion

# Implicit type conversion
# explicit type conversion

# a = 12
# print(12/3)    # 4.0       # implicit type conversion

# a = 12
# print(12//3)    # 4       # explicit type conversion

# INPUT and OUPTUP

# name = 'Preet'
# age = 20
# print(name, age)   # output

# name = 'Tirht'
# age = '21'
# print(name , age)    # Tirht 21

# name = 'Tirht'
# age = '21'
# print(name + age)     # Tirht21

# name = 'Tirht'
# age = 21
# print(name + age)    # error , kyoki string our int ka addition nahi ho sakta


# Raw string 
# preet = r'Preet Love Python'
# print(preet)

# p = r"I am learning data science cource"
# print(p)


# Formating string
# name = 'preet'
# age = 20
# print(f"My name is {name}, and my age is {age}")

# name = 'preet'
# age = 20
# department = 'Coumputer'
# print(f"My name is {name}, my age is {age} and department is {department}")


# name = input("Enter Your Name :-")      # input
# age = int(input("Enter Your Age :-"))
# print(f"My name is {name} and my age is {age}")

# name = input("Enter your name :-")
# age = int(input("Enter your age :-"))
# department = input("Enter your department :-")
# print('Your name is',name,', age is',age,'and department is',department)


# questions 

# accepts the numbers from users
# p = int(input("Enter the numbers :-"))
# print(p)

# accepts the age from the user and print it
# age = int(input("Enter your age :-"))
# print(age)

# department = input("Tell me your department :-")
# print(f'Your deartment is {department}')


# what are the operators 

# Operators are symbols that perform operations on variables and values.

# Arithmetic Operators
# Arithmatic operators perform mathmatical operations

# addition        =  +
# subtraction     =  -
# multiplication  =  *
# division        =  /
# floor division  =  //
# modulus         =  % 
# Exponention     =  **

# a = 18
# b = 6
# print(a + b)     # 24
# print(a - b)     # 12
# print(a * b)     # 108
# print(a / b)     # 3.0
# print(b / a)     # 0.3333
# print(a % b)     # 0
# print(a // b)    # 3
# print(a ** b)    # 34012224
# print(3**3)        # 27


# a = 11
# b = 5
# print(a + b)     # 16
# print(a - b)     # 6
# print(a * b)     # 55
# print(a / b)     # 2.2
# print(b / a)     # 0.4545
# print(a % b)     # 1
# print(a // b)    # 2
# print(a ** b)    # 161051

# print(18+30-10*2/2)     # 38.0
# print(18+30-10*2//2)     # 38


# Assignment Oerators
# Assignment operators are used to assign values to variable.
# python also provide compound assignment operators that perform operations 

# Compound assignment operator
# compound assignment operator combiens arithmetic operation with assignment.

# add and assign       =  +=
# subtract and assign  =  -=
# multiply and assign  =  *=
# divide and assign    =  /=
# floor divide and assign  =  //=
# modulus and  assign  =  %=
# Exponentiation and assign = **=

# a = 18
# print(a + 18)     # 36

# b = 11
# print(b + a)      # 29

# python line by line code ko run karta he 

# a = 20
# a = 40
# print(a)     # 40

# a = 11
# a = a + 11
# print(a)    # 22

# a = 18 
# a = a + 18    # 36
# a = a + 18 + 6    # 54 + 6
# print(a)      # 60

# Compound assignment operations

# a = 18
# a += 30
# print(a)     # 48

# b = 11
# b += 21
# b += 11
# print(b)    # 43

# p = 18
# p -= 11
# print(p)     # 7

# b = 10
# b *= 2
# print(b)     # 10

# c = 15
# c /= 3
# print(c)     # 5.0

# d = 20
# d //= 5
# print(d)     # 4

# e = 21
# e %= 10
# print(e)     # 1


# f = 11
# f **= 2
# print(f)     # 121


# comparision operator
# comparision operators, also called relational operators, are used to compare two values.

# ==  : Double equl to
# !=  : not equl to
# >   : greater than
# <   : less than 
# >=  : Greater than or equl to
# <=  : less than or equl to

# ==   : double equl to
# a = 18
# b = 18
# print(a == b)      # true

# a = 18
# b = 30
# print(a == b)      # false

# !=  : not equl to
# a = 11
# b = 11
# print(a != b)     # false

# a = 18
# b = 11
# print(a != b)     # true

# >  : greater than
# a = 11
# b = 18
# print(a>b)      # false

# a = 18.1
# b = 18
# print(a>b)      # true

# < : less than
# a = 16
# b = 16.1
# print(a<b)      # true

# a = 11
# b = 11
# print(a<b)      # false

# >=  : greater than equl to
# a = 12
# b = 12
# print(a >= b)     # true
  
# print(18 >= 31)    # false

# print(18 >= 18)    # true

# <=  : less than equl to
# print(21 <= 44)     # true

# print(18 <= 18)     # true
 
# print(51 <= 11)     # false


# comparison operators will work with numbers but you can use them with strings as well.
# strings will be comparing the Ascii values of string.

# print(ord('A'))    # 65   , 65 is askai value, # unicode
# print(ord('B'))    # 66

# print('A' > 'B')   # false

# Multiple charcter

# print('ABD' > 'ABC')    # true

# print('ABC' > 'ABD')    # flase

# print("ABC" < "ACB")    # true

# print("RDC" < "AQR")    # false

# print('abc' >= 'abc')   # true

# print('abd' <= 'acb')     # true

# string and integer ko compair nahi kar sakte 
# print(57 > 'A')     


# Logical operators
# logical operators in python are used to combine multiple conditions and return a Boolean result(TRUE our FALSE)

# AND :- Rrturn true if both condition are true
# OR :- Return true if at least one codintion is true
# Not :- Reverse the boolean value