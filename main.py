from equipment import Equipment, IpadEquipment, laptopEquipment, ArduinoEquipment



def show_all(equipments):
    for e in equipments:
        print(f"{e.get_student_name()} - Equipment ID: {e.get_equipment_id()} days: {e.days()} left")

def find_loans(equipments, name):
    for e in equipments:
        if e.get_student_name().lower() == name.lower():
            return True
    return False

def main():
    equipments = [IpadEquipment("John", "001", 10),]
    while True:
        print("1 View  2 Lend 3 Return 4 Search and days left 5 Advance day  0 Exit")
        choice = input("Choice: ")
        if choice == "1":
            show_all(equipments)
        elif choice == "2":
            studentName = input("Enter your name: ")
            equipmentName = input("Enter equipment type (Ipad, Laptop, Arduino): ")
            equipmentId = input("Enter Equipment id: ")
            days = int(input("Enter number of days: "))
            if find_loans(equipments, studentName):
                print(f"{studentName} already has a loan.")
            else:
                if equipmentName.lower() == "ipad":
                    equipments.append(IpadEquipment(studentName, equipmentId, days))
                elif equipmentName.lower() == "laptop":
                    equipments.append(laptopEquipment(studentName, equipmentId, days))   
                elif equipmentName.lower() == "arduino":
                    equipments.append(ArduinoEquipment(studentName, equipmentId, days))

        elif choice == "3":
            studentName = input("Enter your name: ")
            equipmentId = input("Enter Equipment ID: ")
            for e in equipments:
                if e.get_equipment_id().lower() == equipmentId.lower() and e.get_student_name().lower() == studentName.lower():
                    equipments.remove(e)
                    print(f"Equipment returned by {studentName}.")
                else:
                    print("Equipment not found.")

        elif choice == "4":
            studentName = input("Enter your name: ")
            equipmentId = input("Enter Equipment ID: ")
            for e in equipments:
                if e.get_equipment_id().lower() == equipmentId.lower() and e.get_student_name().lower() == studentName.lower():
                    print(f"Equipment ID: {e.get_equipment_id()} is loaned to {e.get_student_name()} with {e.days()} days left.")
                    break
            else:
                print("Equipment not found.")

        elif choice == "5":
            for e in equipments:
                e.remove_days()
        elif choice == "0":
            break
        else:
            print("Please choose 1, 2 or 0.")
 
 
main()


