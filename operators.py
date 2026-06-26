Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthemathics
a=3
b=9
print9a+b)
SyntaxError: unmatched ')'
print(a+b)
12
print(a-b)
-6
print(a*b)
27
print(a//b)
0
print(a/b)
0.3333333333333333
print(a**b)
19683
print(a%b)
3


#assignment
a=3
b=9
print(a+=b)
SyntaxError: invalid syntax
printa+b
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    printa+b
NameError: name 'printa' is not defined. Did you mean: 'print'?
a+b
12
a+=b
b
9
a
12
b+=a
a
12
b
21
print(a)
12
a-=b
a
-9
b
21



#comparsion
a=2
b=4
a<b
True
b<a
False
a>b
False
b>b
False
b>a
True
a<=b
True
a>=b
False
a!b
SyntaxError: invalid syntax
a!=b
True
a==b
False



#logical
a=3
b=6
a<b and b>a
True
a<=b and b>=b
True
a!=b and b!=a
True
a<b or b>a
True
>>> a<b not b>a
SyntaxError: invalid syntax
>>> a<b  not a>b
SyntaxError: invalid syntax
>>> a==b not a!=b
SyntaxError: invalid syntax
>>> 
>>> 
>>> 
>>> 
>>> #membership
>>> a=4
>>> type(a) is int
True
>>> type(a) is not int
False
>>> b=6.7
>>> type(b) is float
True
>>> type(b) is str
False
>>> c='chandu'
>>> type(c) is str
True
>>> d=7+9j
>>> type(d) is str
False
>>> type(d) is complex
True
>>> f=True
>>> typr(f) is str
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    typr(f) is str
NameError: name 'typr' is not defined. Did you mean: 'type'?
>>> type(f)is not bool
False
>>> type(f) is bool
True
>>> 
>>> 
