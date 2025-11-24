class Users():
    def __init__(self, userID, name, email):
        self.__activeReservations = 0
        self.__userID = userID
        self.__name = name
        self.__email = email

    def getUserID(self):
        return self.__userID
    
    def getName(self):
        return self.__name
    
    def getEmail(self):
        return self.__email
    
    def getMaxReservations(self):
        return self.__maxReservations

class Student(Users):
    def __init__(self, userID, name, email):
        super().__init__(userID, name, email)
        self.__maxReservations = 2
        
class Staff(Users):
    def __init__(self,userID, name, email):
        super().__init__(userID, name, email)
        self.__maxReservations = 5

Billy = Student("OB1KINOB","Billy", "BillE@oundleschool.org.uk")
Omar = Staff("123ABC","Omar","Omar@oundleschool.org.uk")

Billy.getMaxReservations
Omar.getMaxReservations