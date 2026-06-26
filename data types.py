Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #datatypes
>>> a=100
>>> type(a)
<class 'int'>
>>> b=4.5,8.9,7.8
>>> type(b)
<class 'tuple'>
>>> b=4.6
>>> type(b)
<class 'float'>
>>> c='code'
>>> type(c)
<class 'str'>
>>> c='code','code'
>>> type(c)
<class 'tuple'>
>>> d="chandu"
>>> type(d)
<class 'str'>
>>> e='''chandu'''
>>> type(e)
<class 'str'>
>>> f=9+8j
>>> type(f)
<class 'complex'>
>>> f=9j
>>> type(f)
<class 'complex'>
>>> f=5+9i
SyntaxError: invalid decimal literal
>>> g=true
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    g=true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> g=True
>>> type(g)
<class 'bool'>
>>> g=false
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    g=false
NameError: name 'false' is not defined. Did you mean: 'False'?
g=False
type(g)
<class 'bool'>
