#Create Student class that take name and marks of three subjects as arguments in constructor Then Create a method to print the average





class Student :   #Making Class
    def __init__(self):   #Constructor Deafult One
        pass
    def __init__(self , name , subject_1 , subject_2 , subject_3):
        self.name = name
        self.subject_1 = subject_1
        self.subject_2 = subject_2
        self.subject_3 = subject_3
        print("Average is Averaging.........")
        
    def average(self):
        avg  =  (self.subject_1  + self.subject_2 + self.subject_3) / 3 
        return avg
        
        
s1  =  Student("Mr Umer" ,   20 , 30 ,40)
print (f"Thats Your Result {s1.name} {s1.average()}")