class Equipment:
    def __init__(self, student_name, id, days):
        self.__student_name = student_name
        self.__id = id
        self.__days = days

class IpadEquipment(Equipment):
    def __init__(self,name, id, days):
        super().__init__(name, id, days)

class laptopEquipment(Equipment):
   def __init__(self,name, id, days):
      super().__init__(name, id, days)

class ArduinoEquipment(Equipment):
   def __init__(self, name, id, days)
      super().__init__(name, id, days)