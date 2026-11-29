import csv

from equipment import Equipment, ipadEquipment, laptopEquipment, arduinoEquipment

FILENAME = "equipments.csv"

def make_equipments(row):
    studentName, equimentId, days = row[1], row[2], int(row[3])
    if row[0].lower() == "ipad":
        return ipadEquipment(studentName, equimentId, days)
    elif row[0].lower() == "laptop":
        return laptopEquipment(studentName, equimentId, days)
    elif row[0].lower() == "arduino":
        return arduinoEquipment(studentName, equimentId, days)    

def load_equipments(filename):
    equipments = []
    try:
        with open(filename, newline='') as f:
            for row in csv.reader(f):
                equipments.append(make_equipments(row))
    except FileNotFoundError:
        print(f"No saved loans yet.")
    return equipments
 

def save_equipments(equipments, filename):
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        for e in equipments:
            writer.writerow(e.to_row())

def ask_days(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 0 and value <= 7:
                return value
            else:
               print("The day cannot be below 0 and above 7.")        
        except ValueError:
            print("Please type a whole number, for example 5.")


def show_all(equipments):
    for e in equipments:
        print(f"{e.get_student_name()} - Equipment ID: {e.get_equipment_id()}, days: {e.days()} left")

def find_loans(equipments, studentName):
    for e in equipments:
        if e.get_student_name().lower() == name.lower():
            return True
    return False

def loaned_already(equipments, equipmentId):
    for e in equipments:
        if e.get_equipment_id().lower() == equipmentId.lower():
            return True
    return False

def main():
    equipments = load_equipments(FILENAME)
    while True:
        print("1 View  2 Loan 3 Return 4 Search and Check Days left 5 Advance Day  0 Save and Exit")
        choice = input("Choice: ")
        if choice == "1":
            show_all(equipments)
        elif choice == "2":
            studentName = input("Enter your full name(including middle name): ")
            reserved = False
            while reserved == False:
                    equipmentName = input("Enter equipment type (Ipad, Laptop, Arduino): ")
                    if equipmentName.lower() == "ipad":
                        equipmentId = input("Enter Equipment id: ")
                        if loaned_already(equipments,equipmentId) == True:
                            print("This equipment has already been loaned out")
                            reserved = True
                        else:
                            days = ask_days("Enter number of days: ")
                            equipments.append(ipadEquipment(studentName, equipmentId, days))
                            reserved = True

                    elif equipmentName.lower() == "laptop":
                        equipmentId = input("Enter Equipment id: ")
                        if loaned_already(equipments,equipmentId) == True:
                            print("This equipment has already been loaned out")
                            reserved = True
                        else:
                            days = ask_days("Enter number of days: ")
                            equipments.append(laptopEquipment(studentName, equipmentId, days))
                            reserved = True
                        
                       
                    elif equipmentName.lower() == "arduino":
                        equipmentId = input("Enter Equipment id: ")
                        if loaned_already(equioments,equipmentId) == True:
                            print("This equipment has already been loaned out")
                            reserved =True
                        else:
                            days = ask_days("Enter number of days: ")
                            equipments.append(arduinoEquipment(studentName, equipmentId, days))
                            reserved = True
                        
                    
                    else:
                        print("Invalid equipment type. Please choose from Ipad, Laptop, or Arduino.")

                

        elif choice == "3":
            studentName = input("Enter your full name(including middle name): ")
            equipmentId = input("Enter Equipment ID: ")
            returned= False
            for e in equipments:
                if e.get_equipment_id().lower() == equipmentId.lower() and e.get_student_name().lower() == studentName.lower():
                    equipments.remove(e)
                    print(f"Equipment returned by {studentName}.")
                    returned = True
            if not returned:
                print("Could not find a student with the equipment id entered")

        elif choice == "4":
            studentName = input("Enter your full name(including middle name): ")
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
                e.check_days()
        elif choice == "0":
            save_equipments(equipments, FILENAME)
            print("Equipments loaned:", len(equipments))
            break
        else:
            print("Please choose 1, 2 or 0.")
 
 
main()


