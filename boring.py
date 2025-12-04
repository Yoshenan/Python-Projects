import matplotlib.pyplot as plt
import numpy as np
import queue 

class MyClass:

    def __init__(self):
        self.task = queue()
        self.task = []
    def myBored(self, noClass, lazy):
        self.nc = noClass
        self.l = lazy

        user_input = input(f"Enter no of classes : ").strip()

        if user_input:
            try:
                noClass = int(user_input)
            except ValueError:
                print("Invalid number entered, using default argument.")

        print(f"Checking mood for {noClass} classes...")

        try:
            if noClass == 1:
                print("Dw, you can be productive!")
                self.nc = noClass
            else:
                print("Bored as f")
        except Exception as e:
            print("Error:", e)

    def dailyRoutine(self, noClass, activities):
        self.ac = activities
        ac = {"badminton", "cycling", "chores", "farming"}

        print("\nYour activities:")
        for activity in ac:
            print("-", activity)
       

    def plotGraph(self):
        classes = np.array([0,self.nc])
        energies = np.array([self.start_energy,self.energy])
        plt.plot(classes, energies , marker = "o" )
        plt.title("Class vs Energy")
        plt.xlabel("class")
        plt.ylabel("energy")
        plt.show()

    def enPoints(self):
        self.start_energy= int(input("Enter energy level: "))
        self.energy = self.start_energy
        energy_drain = self.nc * 20
        self.energy -= energy_drain 
        if(self.energy < 0 ):
            print("sleep")
            self.energy += 10
        elif(self.energy == 70 ):
            print("You can date a baddie")
            self.energy-=30
        elif(self.energy == 50):
            print("go on for another activity")
        else:
            print("depleted energy")

    def log_task(self , task ,energy):
        self.task.append(task , self.energy)
        print(f"added task :  {task}  and energy is : {self.energy}")
        if queue.Empty():
            return -1
        
        
        
        
     
        
       


if __name__ == "__main__":
    obj = MyClass()
    obj.myBored(5, "lazy") 
    obj.dailyRoutine(2, ["sleeping"])
    obj.enPoints()   
    obj.plotGraph()
         
    

    
    
 


    