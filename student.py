class Student:
    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    def calculate_average(self):
        
        total = sum(self.marks.values())
        count = len(self.marks)
        return total/count
    
    def display_info(self):
        print(f"NAME: {self.name}")
        print(f"ROLL NO: {self.roll_no}")
        print(f"MARKS: {self.marks}")
    
marks_dict = {
    "physics" : 33
}

student1 = Student("rana",1100,marks_dict)
student1.display_info()