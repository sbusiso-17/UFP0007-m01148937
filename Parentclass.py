class Equipment:
    def __init__(self, name, id, days):
        self.__name = name
        self.__id = id
        self.__days = days


    def set_availability(self, availability):
        self.__availability = True
        self.availability = availability

    def reserve(self):
        if self.__availability == True:
            self.__availability = False
            print(f"{self.__name} (ID: {self.__id}) has been reserved.")
        else:
            print(f"{self.__name} (ID: {self.__id}) is not available for reservation.")

    def display_info(self):
        print(f"Equipment Name: {self.__name}")
        print(f"Equipment ID: {self.__id}")
        print(f"Availability: {self.__availability}")

    def get_availability(self):
        return self.__availability

    def check_day(self): 
        if self.__days > 0:
            print(f"You have {self.__days} days left to return the equipment.")
        else:
            print("The equipment is overdue. Please return it immediately.")

    def set_days(self, days):
        self.__days = days

    def remove_days(self, days):
        self.__days -= days
        if self.__days < 0:
            self.__days = 0

    def return_equipment(self):
        self.__availability = True
        print(f"{self.__name} (ID: {self.__id}) has been returned.")




