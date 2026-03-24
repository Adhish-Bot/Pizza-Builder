class Pizza:
    def __init__(self,size,crustType,toppings):
        self.size = size
        self.crustType = crustType
        self.toppings = list(toppings)
    
    def addToppings(self):
        while True:
            usertopping = input(f"Choose a toping to add(Type (done) when finished): ")
            
            if usertopping == "done":
                break
            else:
                self.toppings.append(usertopping)
                
    def removeToppings(self):
        while True:
            
            if not self.toppings:
                break
            else:
                removeTop = input(f"Would you like to remove anything form this list \n{self.toppings}\nType (no) if you dont want to remove anything \n") 
            
            if removeTop == "no":
                break
            elif removeTop in self.toppings:
                self.toppings.remove(removeTop)
            else:
                print(f"The iteam {removeTop} is not in this list")
                
    def printOrder(self):
        while True:
            
            self.addToppings()
            self.removeToppings()
            finalSay = input("Type(done) if you are done with your order: ")
            
            if finalSay == "done":
                print("---Your Final Order---")
                print(f"Size: {self.size} \nCrust: {self.crustType}")
                if self.toppings:
                    print(f"Toppings: {', '.join(self.toppings)}")
                else:
                    print("Toppings: No toppings on your pizza!")
                break

            

    
pizza1 = Pizza("big","soft",[])
pizza2 = Pizza("small","Hard",[])

pizza1.printOrder()
pizza2.printOrder()
