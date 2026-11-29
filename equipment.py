class Equipment:
    def __init__(self, student_name, equipment_id, base_days):
        self.__student_name = student_name
        self.__equipment_id = equipment_id
        self.__base_days = base_days

    def get_equipment_id(self):
        return self.__equipment_id

    def get_student_name(self):
        return self.__student_name

    def days(self):
        return self.__base_days

    def remove_days(self):
        self.__base_days -= 1

        
class ipadEquipment(Equipment):
    def days(self):
        return super().days() + 5

    def check_days(self):
        if super().days() <= 0:
            print(f"Ipad with equipment id {super().get_equipment_id()} is overdue from student {super().get_student_name()}.")

    def to_row(self):
        return ["Ipad", super().get_student_name(), super().get_equipment_id(), super().days()]

class laptopEquipment(Equipment):
    def days(self):
        return super().days() + 3

    def check_days(self):
        if super().days() <= 0:
            print(f"Laptop with equipment id {super().get_equipment_id()} is overdue from student: {super().get_student_name()}.")
    def to_row(self):
        return ["Laptop", super().get_student_name(), super().get_equipment_id(), super().days()]

class arduinoEquipment(Equipment):
    def days(self):
        return super().days() + 1

    def check_days(self):
        if super().days() <= 0:
            print(f"Arduino with equipment id {super().get_equipment_id()} is overdue from student: {super().get_student_name()}.")

    def to_row(self):
        return ["Arduino", super().get_student_name(), super().get_equipment_id(), super().days()]

   