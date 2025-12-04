import json

file_name = "expenses.json"

def load_data():
     try:
        with open(file_name, "r") as file:
            return json.load(file)
     except (FileNotFoundError, json.JSONDecodeError):
         return []
     
def save_data(data):
    try:
        with open(file_name , "w") as file:
            return json.dump(data,file , indent=4)
    except:
        print("Failed to save data")

def create_expenses(data,date , category , description , amount):
  user_input = input("Confirm Expenses(Y/N) :  ")
  if(user_input):
      data.append({"date":date , "category" : category ,"description" : description, "amount":  amount})
      save_data(data)
      print("expenses added")
  else:
      print("Invalid")

def view_expenses(data):
    data = load_data()
    if not data:
        print("No expenses recorded yet!\n")
        return

    total = 0
    print("\n=== All Expenses ===")
    for e in data:
        print(f"{e['date']} | {e['category']} | {e['description']} | RM {e['amount']:.2f}")
        total += e['amount']

    print(f"\nTotal Spent: RM {total:.2f}\n")

def average_spending( ):
    data =  load_data()
    if not data:
        print("No expenses recorded yet!\n")
        return
    
    total = 0 
    count = 0
    print("\n=== All Expenses ===")
    for e in data:
     print(f" RM {e['amount']}")
     total += float(e['amount'])
     count += 1

    average = total / count
    print(f"\n Total Average: RM {average:.2f}\n")


    


def main():
    data = load_data()

    while True:
        print("\nExpense Tracker")
        print("1. View Expenses")
        print("2. Create Expenses")
        print("3.Average Spending")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            view_expenses(data)
        elif choice == "2":
            date = input("Enter date:")
            category = input("enter category: ")
            description = input("enter description:")
            amount  = float(input("Enter Amount: "))
            create_expenses(data, date, category, description, amount)
        elif choice == "3":
            average_spending()
        
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()


        
        

