# 6. Practical Project: Hospital Employee Management
# Now let's combine everything we've learned.
# 
# Requirements:
# 1. Create a parent class named Employee.
# 2. Store employee name, ID and salary.
# 3. Create a method to display employee details.
# 4. Create a child class named Doctor.
# 5. Add specialization to the Doctor class.
# 6. Create another child class named Nurse.
# 7. Add department to the Nurse class.

class employee:
    def __init__(self,name,ID,salary):
        self.name = name
        self.Id = ID
        self.salary = salary

    def details(self):
        print("Employee name:",self.name)
        print("Employee ID  :",self.Id)
        print("Employee salary :",self.salary)
class doctor(employee):
    def __init__(self,name,ID,salary,specialization):
        super().__init__(name,ID,salary)
        self.specialization = specialization

    def doctor_information(self):
        self.details()
        print("specialization :",self.specialization)

class nurse(employee):
    def __init__(self, name, ID, salary,department):
        super().__init__(name, ID, salary)
        self.department = department

    def nurse_detail(self):
        self.details()
        print("department :",self.department)

        

doctorss = doctor("divyanshu",123,40000,"cardiologist")
doctorss.doctor_information()

nurses = nurse("pragya",3223,30000,"nurse")
nurses.nurse_detail()