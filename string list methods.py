Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#swaping
a=2
b=4
a,b=b,a
print
<built-in function print>





print(a,b)
4 2
#method2
a=4
b=5
temp=a
a=b
b=temp
print(a,b)
5 4
#method3
a=5
b=6
a=a+b
b=a-b
a=a-b
print(a,b)
6 5
#method4
a=4
b=6
a,b=b,a
print("a=%d,b=%d" %(a,b))
a=6,b=4
a=6
b=7
a=a+b
b=a-b
a=a-b
a=6
b=7
a=a+b
b=a-b
a=5.6
b=6.7
a=a+b
b=a-b
a=a-b
print("a=%f,b=%f" %(a,b))
a=6.700000,b=5.600000
print("a=%2f,b=%3f" %(a,b))
a=6.700000,b=5.600000
print("a=%.2f,b=%.3f" %(a,b))
a=6.70,b=5.600
a="tulasi"
b="raji"
a,b=b,a
print("a=%s,b=%s" %(a,b))
a=raji,b=tulasi
#list
#append
a=[2,3.4,"python",True,False,3+7j]
print(a)
[2, 3.4, 'python', True, False, (3+7j)]
type(a)
<class 'list'>
a=4
type(a)
<class 'int'>
a=[5]
type(a)
<class 'list'>
#append
a=["python","java","html"]
a.append(["ds","c"])
print(a)
['python', 'java', 'html', ['ds', 'c']]
#extend
a=[1,2]
a.extend([3,4])
print(a)
[1, 2, 3, 4]
#insert()
a=["python","java"]
a.insert(1,"css")
print(a)
['python', 'css', 'java']
a=[1,2,3,4]
a.insert(2,"4")
print(a)
[1, 2, '4', 3, 4]
#index()
a=["tulasi","raji"]
a.index("raji")
1
b=a.copy()
b
['tulasi', 'raji']
a.clear()
a
[]
a=[]
a.append("tulasi")
a
['tulasi']
#sort
a=[1,2,3,4,5]
a.sort()
print(a)
[1, 2, 3, 4, 5]
a=[55,66,3334,64356,6789]
a.sort()
print(a)
[55, 66, 3334, 6789, 64356]
a=[4567,8976,456,98,32]
a.sort()
a
[32, 98, 456, 4567, 8976]
#reverse
a="tulasi"
a.reverse()
Traceback (most recent call last):
  File "<pyshell#95>", line 1, in <module>
    a.reverse()
AttributeError: 'str' object has no attribute 'reverse'
a=["tulasi"]
a.reverse()
a
['tulasi']
a=[1,2,3,4,5,6]
a.reverse()
a
[6, 5, 4, 3, 2, 1]
#pop()
a=[3,4,56]
a.pop(3)
Traceback (most recent call last):
  File "<pyshell#104>", line 1, in <module>
    a.pop(3)
IndexError: pop index out of range
a.pop()
56
#count
a=[44,6,7,44,8]
a.count(44)
2
#len()
a=["tulasi"]
a.len()
Traceback (most recent call last):
  File "<pyshell#111>", line 1, in <module>
    a.len()
AttributeError: 'list' object has no attribute 'len'
a.len(a)
Traceback (most recent call last):
  File "<pyshell#112>", line 1, in <module>
    a.len(a)
AttributeError: 'list' object has no attribute 'len'
>>> a="tulasi"
>>> a.len(a)
Traceback (most recent call last):
  File "<pyshell#114>", line 1, in <module>
    a.len(a)
AttributeError: 'str' object has no attribute 'len'
>>> a=["tulasi"]
>>> len(a)
1
>>> #tuple
>>> a=[6,6+7j,6.7,"python",True,False]
>>> a
[6, (6+7j), 6.7, 'python', True, False]
>>> type(a)
<class 'list'>
>>> a=(6,6+7j,6.7,"python",True,False)
>>> a
(6, (6+7j), 6.7, 'python', True, False)
>>> type(a)
<class 'tuple'>
>>> a.count()
Traceback (most recent call last):
  File "<pyshell#124>", line 1, in <module>
    a.count()
TypeError: tuple.count() takes exactly one argument (0 given)
>>> a.count("python")
1
>>> len(a)
6
>>> len("python")
6
>>> a.index(6.7)
2
