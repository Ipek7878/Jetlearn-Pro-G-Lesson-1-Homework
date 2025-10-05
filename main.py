class Dog():
    def __init__(self,name,type,age,gender,favFood):
        self.name=name
        self.type=type
        self.age=age
        self.gender=gender
        self.favFood=favFood
      

        
    def showDetails(self):
        print("The details of the dogs are:")
        print("Name:",self.name)
        print("Type:",self.type)
        print("Age:",self.age)
        print("Gender:",self.gender)
        print("Favorite Food:",self.favFood)
        
    
dog1=Dog("Meatball","Golden Retriever","3 years","male","salmon")
dog1.showDetails()

dog2=Dog("Bella","Shiba Inu","5 years","female","apples")
dog2.showDetails()

dog3=Dog("Nemo","Chow Chow","7 years","male","carrots")
dog3.showDetails()

        
