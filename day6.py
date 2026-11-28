
'''import math

def q(a,b,c):
     x1=(-b+math.sqrt(b**2-4*a*c))/2*a
     x2=(-b-math.sqrt(b**2-4*a*c))/2*a
     return x1,x2

a=float(input())
b=float(input())
c=float(input())

x1,x2=q(a,b,c)
print(x1,x2)

'''

'''
def mul(x,*args):
    for n in args:
        x=x*n

    return x

# 测试
print('mul(5) =', mul(5))
print('mul(5, 6) =', mul(5, 6))
print('mul(5, 6, 7) =', mul(5, 6, 7))
print('mul(5, 6, 7, 9) =', mul(5, 6, 7, 9))
if mul(5) != 5:
    print('mul(5)测试失败!')
elif mul(5, 6) != 30:
    print('mul(5, 6)测试失败!')
elif mul(5, 6, 7) != 210:
    print('mul(5, 6, 7)测试失败!')
elif mul(5, 6, 7, 9) != 1890:
    print('mul(5, 6, 7, 9)测试失败!')
else:
    try:
        mul()
        print('mul()测试失败!')
    except TypeError:
        print('测试成功!')
        '''
'''
def x(n,*args):
    d=n
    for b in args:
        d+=b
        return d

    return n+args
def y(a):
    if a%2==0:
        print("ou")
    else:
        print("ji")

def u(r):
    m=3.14*r**2
    return m

r=int(input())
#m=int(input())

print(u(r))
'''

'''
def b(xm,cs="jc",nl=18):
    print(xm,cs,nl)

b('xw')

print(b)
'''
'''
import random
import math

def s():
   n=random.randint(1,100)
   return n

def p(n):
   return math.sqrt(n)

n=s()
print(n)
print(p(n))
'''
'''
def jia(n,*args):
    d=n
    for b in args:
      d+=b
    return d
def jian(n,*args):
    d=n
    for b in args:
      d-=b
    return d
def chen(n,*args):
    d=n
    for b in args:
      d*=b
    return d
def chu(n,*args):
    d=n
    for b in args:
      d/=b
    return d

print("选功能:1jia,2jian,3chen,4chu")
while True:
    g=int(input())

    match g:
     case 1:
      print("输入俩数字")
      a=int(input())
      b=int(input())
      print(jia(a,b))
     case 2:
        print("输入俩数字")
        a=int(input())
        b=int(input())
        print(jian(a,b))
     case 3:
        print("输入俩数字")
        a=int(input())
        b=int(input())
        print(chen(a,b))
     case 4:
        print("输入俩数字")
        a=int(input())
        b=int(input())
        print(chu(a,b))  
     case 5:
         print("tuichu") 
         break
     
 '''
   


