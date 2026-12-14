salary=0
expenses=[]
def enter_salary():
  global salary
  salary= float(input("Enter your monthly salary:"))
  print("Salary added successfully")

def add_expenses():
  name=input("Enter expense name:")
  amt=float(input("Enter expense amount:"))
  expense={"name":name,"amt":amt}
  expenses.append(expense)
  print("Expense added successfully")

def view_expenses():
  if len(expenses) == 0:
    print("No expenses found")
  else:
    print("\n ------EXPENSE LIST-------")
    for expense in expenses:
      print("name:",expense["name"])
      print("Amount: Rs.",expense["amt"])

def total_expenses():
  total=0
  for expense in expenses:
    total += expense["amt"]
  print("Total Expenses: Rs.",total)

def remaining_salary():
  total =0
  for expense in expenses:
    total += expense["amt"]
  balance= salary-total
  print("Monthly Salary: Rs.",salary)
  print("Total Expenses: Rs.",total)
  print("Remaining salary: Rs.",balance)

def main():
  while True:
       print("\n===== SALARY EXPENSE TRACKER =====")
       print("1. Enter salary")
       print("2. Add Expense")
       print("3. View Expenses")
       print("4. Total Expenses")
       print("5. Remaining Salary")
       print("6. Exit")

       choice = input("Enter your choice:")
       if choice == "1":
        enter_salary()
       elif choice == "2":
        add_expenses()
       elif choice == "3":
         view_expenses()
       elif choice == "4":
         total_expenses()
       elif choice == "5":
          remaining_salary()
       elif choice == "6":
          print("Exit")
          print("Thank You..!")
          break
       else:
          print("Invalid choice..! Try Again")
main()
