class student:
    def __init__(self,name,age,roolnumber):
        self.name = name
        self.age  = age 
        self.roolnumber = roolnumber
    def display(self):
        print("name :",self.name)
        print("age  :",self.age)
        print("rollnumber :",self.roolnumber)

s1 = student("divyanshu sonare",20,"0808cs241113")

s1.display()