class Student:
    def __init__(self,id,name,marks,branch,age):
        self.__id=id
        self.__name=name
        self.__marks=marks
        self.__branch=branch
        self.__age=age
    def get_id(self):
        return self.__id
    def get_marks(self):
        return self.__marks
    def get_name(self):
        return self.__name
    def get_branch(self):
        return self.__branch
    def get_age(self):
        return self.__age
    def set_age(self,age):
        if age>0:
            self.__age=age
        else:
            print("enter a valid age")
    def set_marks(self,marks):
        if (marks>=0) and (marks<=100):
            self.__marks=marks
        else:
            print("enter a valid marks")
    def is_passed(self):
        if self.__marks>=40:
            return True
        else:
            return False
    def grade(self):
        if  self.__marks>=90:
            return "A"
        elif self.__marks>=75:
            return "B"
        elif self.__marks>=60:
            return "C"
        else:
            return "Fail"
    def display(self):
        print(f"{self.__name} and{self.__id} and {self.__age} and {self.__branch} and {self.__marks}")
class StudentManager:
    def __init__(self):
        self.students=[]
    def display_all(self):
        if not self.students:
            print("no students")
        else:
            for student in self.students:
                student.display()
    def search_by_id(self,search_id):
        for student in self.students:
            if student.get_id() == search_id:
                student.display()
        else:
            print("User not found")
    def show_toppers(self):
        if not self.students:
            return None
        total_marks=self.students[0]
        for student in range(1,len(self.students)):
            if total_marks.get_marks()< self.students[student].get_marks():
                total_marks=self.students[student]
        return total_marks
    def add_student(self,id,name,marks,branch,age):
        self.students.append(Student(id,name,marks,branch,age))

def main():
    manager=StudentManager()
    while True:
        print(f"1. Add Student\n2. Display all\n3. Search by Id\n4. Show toppers\n5. Exit")
        choice=int(input("enter the choice"))
        if choice==1:
            id=int(input())
            name=input()
            marks=int(input())
            branch=input()
            age=int(input())
            manager.add_student(id,name,marks,branch,age)
        elif choice==2:
            manager.display_all()
        elif choice==3:
            search_id=int(input())
            manager.search_by_id(search_id)
        elif choice==4:
            topper=manager.show_toppers()
            if topper:

                print(topper.get_name())
        elif choice==5:
            break
        else:
            print("enter the correct choice")
if __name__=="__main__":
    main()


