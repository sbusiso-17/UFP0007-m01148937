class Equipment:
    def __init__(self, name, id, days):
        self.name = name
        self.id = id
        self.days = days


    def set_availability(self, availability):
        self.availability = True
        self.availability = availability

    def reserve(self):
        if self.availability == True:
            self.availability = False
            print(f"{self.name} (ID: {self.id}) has been reserved.")
        else:
            print(f"{self.name} (ID: {self.id}) is not available for reservation.")

    def display_info(self):
        print(f"Equipment Name: {self.name}")
        print(f"Equipment ID: {self.id}")
        print(f"Availability: {self.availability}")

    def get_availability(self):
        return self.availability

    def check_day(self, days):
        self.days = days 
        if self.days > 0:
            print(f"You have {self.days} days left to return the equipment.")
        else:
            print("The equipment is overdue. Please return it immediately.")