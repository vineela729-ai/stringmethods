Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a="python"
len(a)
6
b="python course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1
#count()
a="twinkle twinkle little star"
a.count("twinkle")
2
a.count(" ")
3
a.count("K")
0
#escape sequences
#\n->new line
#\t->tab space
a="name\nmobileno\tmailid"
print(a)
name
mobileno	mailid
b="name:vineela\nmobileno9347396085\tmailid:vineela08@gmail.com"
print(b)
name:vineela
mobileno9347396085	mailid:vineela08@gmail.com
#replace()
a="wait until u succeed"
a.replace("wait","work")
'work until u succeed'
#find a string
a="code"
a[0]
'c'
a.find("d")
2
#upper()
a="python)
SyntaxError: unterminated string literal (detected at line 1)
a="python"
a.upper()
'PYTHON'
b="PYTHON"
b.lower()
'python'
c="python"
c.capitalise()
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    c.capitalise()
AttributeError: 'str' object has no attribute 'capitalise'. Did you mean: 'capitalize'?
c.capitalize()
'Python'
d="python course"
d.title()
'Python Course'
a="hello"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
True
b="hello world"
b.alpha()
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    b.alpha()
AttributeError: 'str' object has no attribute 'alpha'. Did you mean: 'isalpha'?
b.isalpha()
False
c="helloworld"
c.isalpha()
True
e="123456"
e.isdigit()
True
x="vineela1234"
x.isalnum()
True
#strip()
#lstrip()
#rstrip()
a="      vineela      "
a.strip()
'vineela'
a.lstrip()
'vineela      '
a.rstrip()
'      vineela'
#split()
a="python java c c++)
SyntaxError: unterminated string literal (detected at line 1)
a="python java c c++"
a.split()
['python', 'java', 'c', 'c++']
b="i am learning python"
b.split()
['i', 'am', 'learning', 'python']
#join()
a="python","c","c++"
"".join(a)
'pythoncc++'
" ".join(a)
'python c c++'
>>> #concentration
>>> a="python"
>>> b="course"
>>> print(a+b)
pythoncourse
>>> print(a+" "+b)
python course
>>> fname="vineela"
>>> lname="atchana"
>>> print(fname.title()+lname.title())
VineelaAtchana
>>> print((fname+" "+lname).title())
Vineela Atchana
>>> print(fname+" "+lname)
vineela atchana
>>> #formatting
>>> a=3
>>> b=7
>>> print(a+b)
10
>>> print("the sum is "a+b)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> print("the sum is ",a+b)
the sum is  10
>>> city="vja"
>>> print("the city is ",city)
the city is  vja
>>> #format method
>>> a="motu"
>>> b="patlu"
>>> print("hello {}{}".format(a,b))
hello motupatlu
>>> print("hello {} {}".format(a,b))
hello motu patlu
>>> print("hello {} hello {}".format(a,b))
hello motu hello patlu
>>> #fstring
>>> a="chota"
>>> b="bheem"
>>> print(f"hello {a}{b}")
hello chotabheem
>>> print(f"hello {a} {b}")
hello chota bheem
>>> print(f"hello {a} hello {b}")
hello chota hello bheem
