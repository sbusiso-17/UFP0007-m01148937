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