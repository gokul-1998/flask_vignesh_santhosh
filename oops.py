
class Student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    
class Marks:
    def __init__(self,maths,physics,chem,stud:Student):
        self.maths=maths
        self.physics=physics
        self.chem=chem
        self.stud=stud

s1=Student("vignesh",1)
s2=Student("gokul",2)
s3=Student("santhosh",3)


m1=Marks(90,70,89,s1)
m2=Marks("")
m3=


        