class Equipment:
    def __init__(self, student_name, id, days):
        self.__student_name = student_name
        self.__id = id
        self.__days = days


    def set_availability(self, availability):
        self.__availability = True
        self.availability = availability

    def reserve(self):
        if self.__availability == True:
            self.__availability = False
            print(f"{self.__student_name} has reserved equipment number ID: {self.__id} .")
        else:
            print(f"Sorry {self.__student_name} (ID: {self.__id}) is not available for reservation.")

    def display_info(self):
        print(f"Student Name: {self.__student_name}")
        print(f"Equipment ID: {self.__id}")
        print(f"Availability: {self.__availability}")

    def get_availability(self):
        return self.__availability

    def set_days(self, days):
            self.__days = days
            if self.__days < 0:
               self.__days = 0

    def remove_days(self):
            self.__days -= 1
            

    def check_day(self): 
        if self.__days > 0:
            print(f"You have {self.__days} days left to return the equipment.")
        else:
            print("The equipment is overdue. Please return it immediately.")


    def return_equipment(self):
        self.__availability = True
        print(f"{self.__student_name} has returned equipment number ID: {self.__id}.")

student = Equipment("Jacob", "E001", 7)
student.set_availability(True)
student.display_info()
student.reserve()
student.check_day()
student.remove_days()
student.check_day()
student.return_equipment()