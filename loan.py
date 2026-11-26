def reserve(self):
        if self.__availability == True:
            self.__availability = False
            print(f"{self.__student_name} has reserved equipment number ID: {self.__id} .")
        else:
            print(f"Sorry {self.__student_name} (ID: {self.__id}) is not available for reservation.")

def return_equipment(self):
        self.__availability = True
        print(f"{self.__student_name} has returned equipment number ID: {self.__id}.")
