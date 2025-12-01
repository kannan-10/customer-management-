import json
import os

class customer :
    def __init__(self,name,email,phone):  #self.name is the main value and assgined to name
        self.name = name
        self.email = email
        self._phone  = phone #encapsulation

    def get_details(self):
       return f"{self.name},{self.email},{self._phone}"

    def to_dict(self):
        return {
            "type":"customer",
            "name":self.name,
            "email":self.email,
            "phone":self._phone

        }
class premiumcustomer(customer):   #inheritence > created premium customer from customer
    def __init__(self, name, email, phone,points):
        super().__init__(name, email, phone)   #super is used to create a child method with same parameters used in the parent method
        self.points = points #method overriding(polymorphism) = creating extra point feature in child method so it is called method overiding
    
    
    def get_details(self):
        return f"{self.name}|{self._phone}|{self.email} | Points:{self.points}"
    
    def to_dict(self):
        return{ 
            "type"  :"premiumcustomer",
            "name"  :self.name,
            "phone" :self._phone,
            "email" :self.email,
            "points":self.points  
        }

class customermanager:    #these are the file handlings in json laoding data base
    def __init__(self,filepath="data.json"):
        self.filepath = filepath,
        self.customer = self.load_data 

    def load_data(self):
        if not os.path.exists(self.filepath):
            return[] 
    
        with open (self.filepath,"r") as f :  #r is used to read the file
          data = json.load(f)   #with is used to handle file easily

          customers = []

          for item in data:
              if item["type"] == "customer": # calling using the parameter
                  customer.append(customer(item["name"],item["email"],item["phone"]))

              elif item["type"] == "premiumcustomer":
                  customer.apped(premiumcustomer(item["name"],item["email"],item["phone"])) 

                  return customers

    def save_data(self):    #crud operations
        with open(self.filepath,"w")as f :
            json.dump([c.to_dict() for c in self.customer],f,indent=4)

         
    def add_customer(self,customer):  #adding
        self.customer.append(customer)
        self.save_data()

    def find (self,name):      #searching
        for c in self.customer:
            if c.name.lower() == name.lower():
                return c  
        return None
    
    def delete (self,name): #removing
        customer = self.find(name)

        if customer :
            self.customer.remove(customer)
            self.save_data()

            return true
        return False




           

        
    

        

       


 
                
                 
            