class school:
    def __init__(self,name,age,roll,marks):
        self.name = name
        self.age = age
        self.roll = roll
        self.marks = marks
    def details(self):
        print("student_name :",self.name)
        print("student_age  :",self.age)
        print("student_marks:",self.marks)

    def detailss(self):
        if self.marks<40:
            print("result : fail")
        else:
            print("result : pass")

s1 = school("divyanshu",20,"0808cs241113",66)

s1.details()
s1.detailss()

