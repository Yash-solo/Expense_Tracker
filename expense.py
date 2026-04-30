import time
expenses = []

# Fuction to add expense to the list by user,
def add_expense():
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount! Please enter a number.\n")
        return

    category = input("Enter category (food, travel, study, etc): ").strip().lower()
    note = input("Enter note: ").strip()

    expenses.append({
        "Date": time.strftime("%Y-%m-%d"),
        "amount": amount,
        "category": category,
        "note": note
    })

    print("Expense added!\n")

#To see the total expenses of all the categories
def total_expense():
    total = sum(e["amount"] for e in expenses)
    print(f"Total Expense: ₹{total}\n")

#To see the total expenses of a particular category
def category_expense():
    cat = input("Enter category: ").strip().lower()
    total = sum(e["amount"] for e in expenses if e["category"] == cat)

    if total == 0:
        print(f"No expenses found for category '{cat}'\n")
    else:
        print(f"Category '{cat}' Expense: ₹{total}\n")

#To show all the expenses in expenses list
def show_all():
    if not expenses:
        print("No expenses added yet!\n")
        return

    print("\nAll Expenses:")
    print("-" * 30)
    for e in expenses:
        print(f"₹{e['amount']} - {e['category']} - {e['note']}")
    print()

#Save all data to a txt file 
def save_to_file():
    try:
        with open("expenses.txt", "w") as f:
            for e in expenses:
                f.write(f"{e["Date"]}   {e['amount']}   {e['category']}   {e['note']}\n")
        print("Saved to expenses.txt!\n")
    except Exception as e:
        print("Error saving file:", e)

#Delete all the expenses from everywhere!
def delete_all():
    with open("expenses.txt","w")as f:
        f.write(" ")
    time.sleep(2)
    print("All expenses deleted \n")
    expenses.clear()

#realistic use/display 
print()
print("==Welcome to hopi>s Expense Tracker!==")
while True:
    print("\nMenu:")    
    print("1. Add Expense")
    print("2. Total Expense")
    print("3. Category Expense")
    print("4. Show All")
    print("5. Save to File")
    print("6. Exit button")
    print("7. Delete All Expenses")

    choice = input("Choose: ").strip()

    if choice == "1":
        add_expense()
    elif choice == "2":
        total_expense()
    elif choice == "3":
        category_expense()
    elif choice == "4":
        show_all()
    elif choice == "5":
        save_to_file()
    elif choice == "7":
        print("Keep waiting........")
        delete_all()
    elif choice == "6":
        print("Exiting...")
        time.sleep(3)
        print("Goodbye! the program is closed")
        break
    else:
        print("Invalid choice!\n")
