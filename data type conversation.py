Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatypes conversions
int(8)
8
int(4.8)
4
int("python")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("python")
ValueError: invalid literal for int() with base 10: 'python'
int(3+9j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(3+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
float(90)
90.0
float(7.90)
7.9
float('''chandu''')
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    float('''chandu''')
ValueError: could not convert string to float: 'chandu'
float("chandu")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("chandu")
ValueError: could not convert string to float: 'chandu'
float(9+9j)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float(9+9j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0
str(99)
'99'
str(9.990)
'9.99'
>>> str("chandu")
'chandu'
>>> str('''chandu''')
'chandu'
>>> str(''chandu'')
SyntaxError: invalid syntax. Is this intended to be part of the string?
>>> str(9+0j)
'(9+0j)'
>>> str(True)
'True'
>>> str(False)
'False'
>>> bool(90)
True
>>> complex(99)
(99+0j)
>>> complex(99,80)
(99+80j)
>>> bool(90)
True
>>> booi(9.8)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    booi(9.8)
NameError: name 'booi' is not defined. Did you mean: 'bool'?
>>> bool(99.07)
True
>>> bool("priya")
True
>>> bool(9,9)
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    bool(9,9)
TypeError: bool expected at most 1 argument, got 2
>>> bool(90)
True
>>> bool(8j)
True
>>> bool(True)
True
