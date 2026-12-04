# equipment.py stores the functions and classes for the main program

# parent class Equipment stores the information for one equipment loan
class Equipment:
    def __init__(self, student_name, equipment_id, base_days):
        self.__student_name = student_name         # Stores number of days, the fullname of the student and the id of the equipment
        self.__equipment_id = equipment_id
        self.__base_days = base_days               # Encapsulation is only used by this class

# Return the id of the equipment
    def get_equipment_id(self):
        return self.__equipment_id

# Return full name of the student loaning
    def get_student_name(self):
        return self.__student_name

# Return the duration of the loan initially
    def days(self):
        return self.__base_days

# Remove one day off the loan
    def remove_days(self):
        self.__base_days -= 1

# Stores information for students loaning out an Ipad       
class ipadEquipment(Equipment):

# Returns the type of equipment loaned out which is Ipad in this case
    def get_type(self):
        return "Ipad"

# Return days for ipads using day() from the parent class as they get 5 extra days because of demand
    def days(self):
        return super().days() + 5
    
# Sends out an equipment is overdue message if student has no more days left
    def check_days(self):
        if self.days() <= 0:
            print(f"Ipad with equipment id {super().get_equipment_id()} is overdue from student {super().get_student_name()}.")

# Turns code into a list for CSV file
    def to_row(self):
        return ["Ipad", super().get_student_name(), super().get_equipment_id(), super().days()]

# Stores information for students loaning out a Laptop
class laptopEquipment(Equipment):

# Returns the type of equipment loaned out which is Laptop in this case
    def get_type(self):
        return "Laptop"
    
# Return days for laptops using day() from the parent class as they get 3 extra days because of demand
    def days(self):
        return super().days() + 3

# Sends out an equipment is overdue message if student has no more days left
    def check_days(self):
        if self.days() <= 0:
            print(f"Laptop with equipment id {super().get_equipment_id()} is overdue from student: {super().get_student_name()}.")

# Turns code into a list for CSV file
    def to_row(self):
        return ["Laptop", super().get_student_name(), super().get_equipment_id(), super().days()]

# Stores information for students loaning out an Arduino
class arduinoEquipment(Equipment):

# Returns the type of equipment loaned out which is Arduino in this case
    def get_type(self):
        return "Arduino"

# Return days for arduino's using day() from the parent class as they get 1 extra day because of demand
    def days(self):
        return super().days() + 1

# Sends out an equipment is overdue message if student has no more days left
    def check_days(self):
        if self.days() <= 0:
            print(f"Arduino with equipment id {super().get_equipment_id()} is overdue from student: {super().get_student_name()}.")

# Turns code into a list for CSV file
    def to_row(self):
        return ["Arduino", super().get_student_name(), super().get_equipment_id(), super().days()]

