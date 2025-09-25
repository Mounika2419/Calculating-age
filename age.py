from datetime import date
class Person:
    # Initialize the Person object with a name,  country,  and date of  birth
    def  __init__(self,  name,  country,  dob) :
        self.name=name
        self.country=country  
        self.dob=dob
        #  Calculate the age of the person based on their date of birth
        def calage(self) :
            today = date.today()
            age = today.year- self.dob.year
            if today < date(today.year, self.dob.month, self.dob.day) :
                age  -= 1
                return age
            
            # Create three Person objects with different attributes
            person1 = Person("Kavya",  "bvp",  date (2007, 1, 1))
            # Access and print the attributes and calculated age for each person
            print ("calculated age for each person")
            print ("**************************************")
            print("Person 1:")
            print("Name:", person1.name)
            print("Country:", person1.country)
            print("Date of Birth:", person1.dob)
            print("Age:", person1.calage())
