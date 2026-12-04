import csv

from equipment import Equipment, ipadEquipment, laptopEquipment, arduinoEquipment

# Name of the file where the equipment loans are saved
FILENAME = "equipments.csv"

#  Having one row in the CSV file have the equipment loaned and the other information from the class
def make_equipments(row):
    studentName, equipmentId, days = row[1], row[2], int(row[3])
    if row[0].lower() == "ipad":
        return ipadEquipment(studentName, equipmentId, days)
    elif row[0].lower() == "laptop":
        return laptopEquipment(studentName, equipmentId, days)
    elif row[0].lower() == "arduino":
        return arduinoEquipment(studentName, equipmentId, days)    

# Returns a list of equipments from the CSV file and prints a message if list is empty
def load_equipments(filename):
    equipments = []
    try:
        with open(filename, newline='') as f:
            for row in csv.reader(f):
                equipments.append(make_equipments(row))
    except FileNotFoundError:
        print(f"No saved loans yet.")        #Prints message when list is empty or first run of the program
    return equipments
 
# Writing every loan in the list into the csv file row by row
def save_equipments(equipments, filename):
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        for e in equipments:
            writer.writerow(e.to_row())

# Asking user to input the days they want to loan the equipment for which should be an integer and between 1 to 7 days inclusive 
def ask_days(prompt):
    while True:         # Continues to ask until user enters an appropriate number
        try:
            value = int(input(prompt))
            if value >= 1 and value <= 7:
                return value
            else:
               print("The day has to be between 1 and 7 inclusive.")  # Between 1 and 7 inclusive      
        except ValueError:
            print("Please type a whole number, for example 5.")     # Whole number check

# Asking user to enter the type of equipment which should be between ipad, laptop or arduino
def appropriate_equipment(prompt):
    while True:         # Continues to ask until user enters an appropriate equipment
            value = input(prompt)
            if value.lower() == "ipad" or value.lower() == "laptop" or value.lower() == "arduino":
                   return value
            print("Invalid equipment type. Please choose from Ipad, Laptop, or Arduino.")
    
# Checks if the name is a digit
def is_number(name):         
    try:
        float(name)
        return True   # Returns true if a digit is entered
    except ValueError:
        return False  # Returns false if a digit is not entered

# Displays information about student loan including type of equipment, student name, euipment id and days left
def show_all(equipments):
    for e in equipments:
        print(f"{e.get_type()}: {e.get_student_name()} - Equipment ID: {e.get_equipment_id()}, days: {e.days()} left")

# Returns true if the equipment id is in the list to avoid double entry
def loaned_already(equipments, equipmentId):
    for e in equipments:
        if e.get_equipment_id().lower() == equipmentId.lower():
            return True
    return False

# Main function keeps the menu showing until the user exits. It also saves and loads loans 
def main():
    equipments = load_equipments(FILENAME)       # loading the loans from the csv file into the list
    # Keeps user in the menu until 0 is entered
    while True:
        print("1 View  2 Loan 3 Return 4 Search and Check Days left 5 Advance Day  0 Save and Exit")
        choice = input("Choice: ")
        if choice == "1":
            # View displays every loan
            show_all(equipments)
    
        elif choice == "2":
            # Loan ask for all the students information and stores it in a list
            reserved = False        
            while reserved == False :           # Keep asking until correct information is given and a loan is made
                    studentName = input("Enter your full name(including middle name) or 0 to go back to main menu: ")
                    # Incase of entering 2 by mistake creating a way of using 0 to escape without saving any data
                    if studentName == "0":
                        reserved = True
                    elif is_number(studentName) == True:           # Ensures numbers are not entered apart from 0
                        print("Name can not be a digit. Please Enter your full name")
                    else: 
                        # Ask for equipment name from the three options
                        equipmentName = appropriate_equipment("Enter equipment type (Ipad, Laptop, Arduino): ")
                        # Steps for an ipad being loaned out
                        if equipmentName.lower() == "ipad":
                            equipmentId = input("Enter Equipment id: ")      # Ask for the equipment id
                            if loaned_already(equipments,equipmentId) == True:
                                print("This equipment has already been loaned out")
                                # Refuse the equipment id if the same equipment id is on loan already
                                reserved = True
                            else:
                                # Ask for the days as the final information before adding the ipad loan in the list
                                # Uses testing check to ensure integer is entered and no exception
                                days = ask_days("Enter number of days: ")
                                equipments.append(ipadEquipment(studentName, equipmentId, days))    # stores the information in a new line in the list
                                print("Equipment has been loaned out")
                                reserved = True

                        # Same steps as an Ipad but for laptop equipment being loaned out
                        elif equipmentName.lower() == "laptop":
                            equipmentId = input("Enter Equipment id: ")
                            if loaned_already(equipments,equipmentId) == True:
                                print("This equipment has already been loaned out")
                                reserved = True
                            else:
                                days = ask_days("Enter number of days: ")
                                equipments.append(laptopEquipment(studentName, equipmentId, days))
                                print("Equipment has been loaned out")
                                reserved = True
                        
                        # Same steps as Ipad and Laptop but for arduino equipment being loaned out 
                        elif equipmentName.lower() == "arduino":
                            equipmentId = input("Enter Equipment id: ")
                            if loaned_already(equipments,equipmentId) == True:
                                print("This equipment has already been loaned out")
                                reserved =True
                            else:
                                # 
                                days = ask_days("Enter number of days: ")
                                equipments.append(arduinoEquipment(studentName, equipmentId, days))
                                print("Equipment has been loaned out")
                                reserved = True
         
        elif choice == "3":
            # Return asks for the student equipment id and full name to remove the information from the list and return the loan
            returned= False
            while returned == False:        # Keeps asking until correct information is given and a loan is returned
                studentName = input("Enter your full name(including middle name) or 0 to go back to main menu: ")
                # Incase of entering 2 by mistake creating a way of using 0 to escape without saving any data
                if studentName == "0":
                    returned = True 
                elif is_number(studentName) == True:           # Ensures numbers are not entered apart from 0
                    print("Name can not be a digit. Please Enter your full name")
                else:                  
                    # Checking the list for the student's information and if found removes their details or else displays an error message
                    equipmentId = input("Enter Equipment id: ")
                    for e in equipments:
                        if e.get_equipment_id().lower() == equipmentId.lower() and e.get_student_name().lower() == studentName.lower():
                            equipments.remove(e)
                            print(f"Equipment returned by {studentName}.")
                            returned = True
                    if not returned:
                        print("Could not find a student with the equipment id entered")
                        returned = True

        elif choice == "4":
            # Search and check days looks for a specific student loan using their information to check how many days are left and what equipment is owed
            found = False
            while found == False:                   # Keeps asking until correct information is entered and equipment is either found or not
                studentName = input("Enter your full name(including middle name) or 0 to go back to main menu: ")
                # Incase of entering 2 by mistake creating a way of using 0 to escape without saving any data
                if studentName == "0":
                    found = True
                elif is_number(studentName) == True:           # Ensures numbers are not entered apart from 0
                    print("Name can not be a digit. Please Enter your full name") 
                else:                  
                    # Checking the list for the student's information and if found displays the equipment information and student name or else displays equipment not found
                    equipmentId = input("Enter Equipment id: ") 
                    for e in equipments:
                        if e.get_equipment_id().lower() == equipmentId.lower() and e.get_student_name().lower() == studentName.lower():
                            print(f"{e.get_type()} of equipment id: {e.get_equipment_id()} is loaned to {e.get_student_name()} with {e.days()} days left.")
                            found = True
                
                    if found == False:
                        print("Equipment not found")
                        found = True
            3

        elif choice == "5":
            # Advance one day removes one day from the system and displays what loans are overdue
            dayAdvance = input("Enter 5 again to advance one day or enter any other key to cancel: ")
            if dayAdvance == "5":         # Asks to confirm to advance one day incase 5 was entered by mistake
                for e in equipments:
                    e.remove_days()
                    e.check_days()
                print("One day has passed")

        elif choice == "0":
            # Helps user exit the menu, saves all changes in the file and shows how many equipments are loaned
            save_equipments(equipments, FILENAME)
            print("Equipments loaned:", len(equipments))
            break
        else:
            # Displays error message if user enters number outside the options and keeps the user in the program
            print("Please choose 1, 2, 3, 4, 5 or 0.")  
 
 
main()


