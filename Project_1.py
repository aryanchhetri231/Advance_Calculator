                                                             #ADVANCE CALCULATER#


import math
from fractions import Fraction
import numpy as np
import re 
import spacy
import speech_recognition as sr
print('###WELCOME TO THE ADVANCE CALCULATER###')
class simple:
    def __init__(self):
        pass
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def div(self,a,b):
        return a/b
    def mul(self,a,b):
        return a*b
    def mod(self,a,b):
        return a%b
    def square(self,a):
        return a**2
    def cube(self,a):
        return a**3
    def squareroot(self,a):
        return a**(1/2)
    def cuberoot(self,a):
        return a**(1/3)
first=simple()

class logistic:
    def __init__(self):
        pass
    def rectangle(self,l,b):
        return l*b
    def sq(self,l):
        return l*l
    def circle(self,r):
        return (22/7)*r*r
    def rtriange(self,b,h):
        return (1/2)*b*h
    def triangle(self,a,b,c):
        s=(a+b+c)/2
        return ((s-a)*(s-b)*(s-c))**1/2
    def sin(self,d):
        radian=math.radians(d)
        return math.sin(radian)
    def cos(self,d):
         radian=math.radians(d)
         return math.cos(radian)
    def tan(self,d):
         radian=math.radians(d)
         return math.tan(radian)
    def cosec(self,d):
         radian=math.radians(d)
         return 1/math.sin(radian)
    def sec(self,d):
         radian=math.radians(d)
         return 1/math.cos(radian)
    def cot(self,d):
         radian=math.radians(d)
         return 1/math.tan(radian)
    def vcubiod(self,l,b,h):
        return l*b*h
    def vcube(self,s):
        return s**3
    def vsphere(self,r):
        return (4/3)*(22/7)*r**3
    def vcone(self,r,h):
        return (1/3)*(22/7)*r*r*h
    def vcylinder(self,r,h):
        return (22/7)*r*r*h
second=logistic()

class advance:
    def __init__(self):
        pass
    def factorial(self,n):
        if n==1 or n==0:
            return 1
        else:
            return n*self.factorial(n-1)
    def factors(self,n):
        l=set()
        for i in range(1,int(n**0.5)+1):
            if n%i==0:
                l.add(i)
                l.add(n//i)
        return l
    def fraction(self,n1,d1,n2,d2):
        f1=Fraction(n1,d1)
        f2=Fraction(n2,d2)
        add=f1+f2
        sub=f1-f2
        mul=f1*f2
        return f'addition: {add}, subtraction: {sub}, multiplication: {mul}'
    def matrixmul(self,row,cols):
        A=np.random.randint(1,10,size=(row,cols))
        B=np.random.randint(1,10,size=(row,cols))
        return A*B
    def matrixinverse(self,row,cols):
        A=np.random.randint(1,20,size=(row,cols))
        print(f'original matrix: {A}')
        A_inv=np.linalg.inv(A)
        return np.round(A_inv,3)

third=advance()

def ai_calculator(text):

    text=text.lower()
    numbers=list(map(int,re.findall(r'\d+',text)))

    if "add" in text:
        return first.add(numbers[0],numbers[1])

    elif "subtract" in text or "minus" in text:
        return first.sub(numbers[0],numbers[1])

    elif "multiply" in text:
        return first.mul(numbers[0],numbers[1])

    elif "divide" in text:
        return first.div(numbers[0],numbers[1])

    elif "square root" in text:
        return first.squareroot(numbers[0])

    elif "square" in text:
        return first.square(numbers[0])

    elif "cube root" in text:
        return first.cuberoot(numbers[0])

    elif "cube" in text:
        return first.cube(numbers[0])

    elif "rectangle" in text:
        return second.rectangle(numbers[0],numbers[1])

    elif "triangle" in text:
        return second.rtriange(numbers[0],numbers[1])

    elif "circle" in text:
        return second.circle(numbers[0])

    elif "factorial" in text:
        return third.factorial(numbers[0])

    elif "factors" in text:
        return third.factors(numbers[0])

    else:
        return "Sorry I could not understand"

def voice_input():

    r=sr.Recognizer()

    with sr.Microphone() as source:

        print("Speak now...")
        audio=r.listen(source)

    try:
        text=r.recognize_google(audio)
        print("You said:",text)
        return text

    except:
        return "Could not understand voice"

while True:
    print('''
    please choose the option you would like to proceed with: 
    1.simple calculation
    2.logistic calculation
    3.advance calculation
    4.AI calculator 
    5.exit''')

    choice=int(input('enter the the choice: '))
    if choice==1:
        while True:
            print('''
            choose the option you would like to do: 
            1.addition
            2.subtraction
            3.multiplication
            4.division
            5.modulus
            6.square
            7.cube
            8.square root
            9.cube root
            10.return
            ''')
            choice=int(input('enter the choice: '))
            if choice==1:
                a=int(input('enter the first number: '))
                b=int(input('enter the second number: '))
                print(first.add(a,b))
            elif choice==2:
                a=int(input('enter the first number: '))
                b=int(input('enter the second number: '))
                print(first.sub(a,b))
            elif choice==3:
                a=int(input('enter the first number: '))
                b=int(input('enter the second number: '))
                print(first.mul(a,b))
            elif choice==4:
                a=int(input('enter the first number: '))
                b=int(input('enter the second number: '))
                print(first.div(a,b))
            elif choice==5:
                a=int(input('enter the first number: '))
                b=int(input('enter the second number: '))
                print(first.mod(a,b))
            elif choice==6:
                a=int(input('enter the first number: '))
                print(first.square(a))
            elif choice==7:
                 a=int(input('enter the first number: '))
                 print(first.cube(a))
            elif choice==8:
                 a=int(input('enter the first number: '))
                 print(first.squareroot(a))
            elif choice==9:
                 a=int(input('enter the first number: '))
                 print(first.cuberoot(a))
            elif choice==10:
                break

    elif choice==2:
        while True:
            print('''
            choose the logistic option: 
            1.Area of rectangle
            2.Area of square
            3.Area of right angle triangle
            4.Area of triangle
            5.Area of circle
            6.Tan value of any degree
            7.sin value of any degree
            8.cos value of any degree
            9.cosec value of any degree
            10.sec value of any degree
            11.cot value of any degree
            12.volumne of sphere
            13.volume of cuboid 
            14.volume of cube
            15.volume of cylinder
            16.volume of cone
            17.return''')
            choice=int(input('enter the choice: '))
            if choice==1:
                l=int(input('enter the length: '))
                b=int(input('enter the breadth: '))
                print(second.rectangle(l,b))
            elif choice==2:
                l=int(input('enter the length: '))
                print(second.sq(l))
            elif choice==3:
                b=int(input('enter the base: '))
                h=int(input('enter the height: '))
                print(second.rtriange(b,h))
            elif choice==4:
                a=int(input('enter the first side: '))
                b=int(input('enter the second side: '))
                c=int(input('enter the third side: '))
                print(second.triangle(a,b,c))
            elif choice==5:
                r=int(input('enter the radius of the circle: '))
                print(second.circle(r))
            elif choice==6:
                d=int(input('enter the degree: '))
                print(second.tan(d))
            elif choice==7:
                d=int(input('enter the degree: '))
                print(second.sin(d))
            elif choice==8:
                d=int(input('enter the degree: '))
                print(second.cos(d))
            elif choice==9:
                d=int(input('enter the degree: '))
                print(second.cosec(d))
            elif choice==10:
                d=int(input('enter the degree: '))
                print(second.sec(d))
            elif choice==11:
                d=int(input('enter the degree: '))
                print(second.cot(d))
            elif choice==12:
                r=int(input('enter the radius of sphere: '))
                print(second.vsphere(r))
            elif choice==13:
                l=int(input('enter the length of cuboid: '))
                b=int(input('enter the breadth of cuboid: '))
                h=int(input('enter the height of cuboid: '))
                print(second.vcubiod(l,b,h))
            elif choice==14:
                s=int(input('enter the side of the cube: '))
                print(second.vcube(s))
            elif choice==15:
                r=int(input('enter the radius of cylinder: '))
                h=int(input('enter the height of cylinder: '))
                print(second.vcylinder(r,h))
            elif choice==16:
                r=int(input('enter the radius of cone: '))
                h=int(input('enter the height of cone: '))
                print(second.vcone(r,h))
            elif choice==17:
                break

    elif choice==3:
        while True:
            print('''
            choose the option: 
            1.factorial
            2.factors 
            3.Fraction
            4.matrix multiplication
            5.matrix inverse
            6.return''')
            choice=int(input('enter the choice: '))
            if choice==1:
                n=int(input('enter the number for factorial: '))
                print(third.factorial(n))
            elif choice==2:
                n=int(input('enter the number to find factors: '))
                print(third.factors(n))
            elif choice==3:
                n1=int(input('enter the first numerator: '))
                d1=int(input('enter the first denominator: '))
                n2=int(input('enter the seond numerator: '))
                d2=int(input('enter the second denominator: '))
                print(third.fraction(n1,d1,n2,d2))
            elif choice==4:
                row=int(input('enter the row for the matrix: '))
                cols=int(input('enter the cols for the matrix: '))
                print(third.matrixmul(row,cols))
            elif choice==5:
                row=int(input('enter the row for the matrix: '))
                cols=int(input('enter the cols for the matrix: '))
                print(third.matrixinverse(row,cols))
            elif choice==6:
                break

    elif choice==4:
         mode=input("Type 'text' or 'voice': ")
         if mode=="text":
            query=input("Enter your request: ")
            result=ai_calculator(query)
            print("Result:",result)
         elif mode=="voice":
            query=voice_input()
            result=ai_calculator(query)
            print("Result:",result)
    elif choice==5:
        exit()

