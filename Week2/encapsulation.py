class Student:
    def __init__(self,name,marks):
        self.__name = name
        self.__marks = marks
    def set_marks(self,marks):
        if(marks >= 0 and marks <= 100):
            self.__marks = marks
        else:
            print("Invalid marks. Please enter a value between 0 and 100.")
    def get_marks(self):
        return self.__marks
if __name__ == "__main__":
    student1 = Student("John", 85)
    print(student1.get_marks()) 
    student1.set_marks(95)
    print(student1.get_marks()) 
    student1.set_marks(110) 
    