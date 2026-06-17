class student():
    def __init__(self,name,rollnumber):
        self.name = name
        self.rollnumber = rollnumber
    def studentinfo(self):
        return f"{self.name}'s roll number is {self.rollnumber}"
std1=student('kalyan',15)
std2=student('ravi',14)
print(std1.studentinfo())
print(std2.studentinfo())
        