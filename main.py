import os
import csv,math,json
from datetime import datetime
expenses = [
]
budgets = {}
CTG = ["Food","Travel","Education","Fitness","Shopping","Entertainment","Health","Personal","Other"]
PAYM = ["Cash","UPI","Debit Card","Credit Card","Bank Transfer","Other"]
def load_data():
    global expenses, budgets, count

    try:
        with open("spendwise_data.json", "r") as file:
            data = json.load(file)

            expenses = data["expenses"]
            budgets = data["budgets"]

    except FileNotFoundError:
        print("No previous data found. Starting fresh.")
    count = max(
        (expense["expense_id"] for expense in expenses),
        default=100
        )
def save_data():
    data = {
        "expenses": expenses,
        "budgets": budgets
    }

    with open("spendwise_data.json", "w") as file:
        json.dump(data, file, indent=4)
def AE(count):
    print("========== ADD NEW EXPENSE ==========")
    while True:
        try:
            Title = input("\nExpense Title:").strip()

            if(Title==""):
                raise ValueError("Title cannot be empty or only spaces!")
            break
        except ValueError as e:
            print(f"Error: {e}")
    while True:
        try:
            Amount = float(input("Amount:"))

            if not math.isfinite(Amount) or Amount <= 0:
                print("Amount must be a valid positive number")
                continue
            break

        except ValueError as e:
            print(f"Error: {e}")

    print("Select Category:\n")
    i = 0
    for ctg in CTG:
        i += 1
        print(f"{i}. {ctg}")

    while True:
        try:
            category = int(input("Enter Category Number:"))

            if(category > len(CTG) or category <= 0):
                print(f"Choice must be between 1-{len(CTG)}")
                continue
            break

        except ValueError:
            print("Number is not a Integer")

    while True:
        try:
            print("Enter Date:")
            print("Press Enter for today's date")
            Date = input("Or enter date (YYYY-MM-DD):").strip()
            if(Date==""):
                valid_date_obj = datetime.now().date().isoformat()
            else:
                valid_date_obj = datetime.strptime(Date, "%Y-%m-%d").date().isoformat()
                if valid_date_obj > datetime.now().date().isoformat():
                    raise ValueError("Future date is not allowed! Enter today's or a past date.")
            
            break

        except ValueError as e:
            print(f"Error: {e}")
    print("Select Payment Method:\n")
    j = 0
    for pay in PAYM:
        j += 1
        print(f"{j}. {pay}")

    for attempt in range(3):
            try:
                paymemtM = int(input("Enter Payment Method No:"))
    
                if(paymemtM > len(PAYM) or paymemtM <= 0):
                    print(f"Choice must be between 1-{len(PAYM)}")
                    continue
                break
    
            except ValueError:
                print("Number is not a Integer")
    
    else:
        print("Too many failed attempts! Exiting program.")
        return count
    count += 1
    Description = input("Description:").strip()
    expenses.append({
    "expense_id": count,
    "title": Title,
    "amount": Amount,
    "category": CTG[category-1],
    "date": valid_date_obj,
    "payment_method": PAYM[paymemtM-1],
    "description": Description
    })
    return count
def Display(expense):
    print(f"{expense["expense_id"]:<10}{expense["title"][:20]:<20}{expense["category"]:<15}{expense["amount"]:<8.2f}{expense["date"]:>15}")
def display_formet():
    print(f"{'ID':<10}{'Title':<20}{'Category':<15}{'Amount':<8}{'date':>15}")
def display_formet_line():
    print("-----------------------------------------------------------------")
def VE():
    total = 0
    count = 0
    print("SPENDWISE - ALL EXPENSES\n")
    if(not expenses):
        print("\nNo Expenses found")
    else: 
        display_formet()
        display_formet_line()
        for i in range(len(expenses)):
            Display(expenses[i])
            total += expenses[i]["amount"]
            count += 1
        display_formet_line()
        print(f"Total expenses -> {total:.2f}")
        print(f"Total transactions -> {count}")
def DE():
    if not expenses:
        print("\nNo Expenses found\n")
        return
    print("\n========== DELETE EXPENSE ==========\n")
    num = -1
    while True:
        try:
            exid = int(input("Enter Expense ID: "))
            if exid <= 0:
                raise ValueError("Expense ID must be a positive number!")
            break
        except ValueError as e:
            print(f"Error : {e}")
    for i in range(len(expenses)):
        if exid == expenses[i]["expense_id"]:
            print("Expense Found:\n")
            Display(expenses[i])
            num = i
            break
    if num == -1:
        print(f"No expnese found with expense id {exid}")
        return
    while True:
        try:
            confirmation= input("\nAre you sure you want to delete? (Y/N): ").strip().lower()
            if(not(confirmation== "y" or confirmation== "n")):
                raise ValueError ("Please respond in Y/N")
            break
        except ValueError as e:
            print(f"Error : {e}")
    if(confirmation== "y"):
        expenses.pop(num)
        save_data()
        print("Expense deleted successfully!")
    else:
        print("Deletion cancelled. Expense was not removed.")

def SE():
    print("\n========== SEARCH EXPENSES ==========\n")
    if(not expenses):
        print("No Expense Found")
        return
    print("1. Search by Expense ID")
    print("2. Search by Title")
    print("3. Search by Category")
    print("4. Search by Date")
    print("5. Back to Main Menu")
    while True:
        try:
            get_choice = int(input("Enter your choice: "))
            if(get_choice < 1 or get_choice > 5):
                raise ValueError ("Please choose between (1-5)")
            break
        except ValueError as e:
            print(f"Error: {e}")
    if(get_choice==1):
        while True:
            try:
                data = int(input("\nEnter Expense id: "))
                if data <= 0:
                    raise ValueError("Expense ID must be positive")
                break
            except ValueError as e:
                print(f"Error : {e}")
        k=0
        for i in range(len(expenses)):
            if(data == expenses[i]["expense_id"]):
                if(k==0):
                    display_formet()
                    display_formet_line()
                    k=1
                Display(expenses[i])
        if(k==0):
            print(f"No expense found with expense id {data}")
        if k==1:
            display_formet_line()
    elif(get_choice==2):
        while True:
            try:
                data = input("\nEnter Title: ").strip().lower()
                if(data==""):
                    raise ValueError ("Search title cannot be empty!")
                break
            except ValueError as e:
                print(f"Error : {e}")
        k=0
        for i in range(len(expenses)):
            if data in expenses[i]["title"].lower():
                if(k==0):
                    display_formet()
                    display_formet_line()
                    k=1
                Display(expenses[i])
        if(k==0):
            print(f"No expense found with title {data}")
        if k==1:
            display_formet_line()
    elif(get_choice==3):
        data = input("Enter Category: ").strip().lower()
        k=0
        for i in range(len(expenses)):
            if data == expenses[i]["category"].lower():
                if(k==0):
                    display_formet()
                    display_formet_line()
                    k=1
                Display(expenses[i])                
        if(k==0):
            print(f"No expense found with Category {data}")
        if k==1:
            display_formet_line() 
    elif(get_choice==4):
        while True:
            try:
                data = input("Enter date (YYYY-MM-DD):").strip()
                vaild_date = datetime.strptime(data, "%Y-%m-%d").date().isoformat()
                if(vaild_date>datetime.now().date().isoformat()):
                    raise ValueError("Future date is not allowed enter valid date")
                break
            except ValueError as e:
                print(f"Error: {e}")
        k=0
        for i in range(len(expenses)):
            if vaild_date == expenses[i]["date"]:
                if(k==0):
                    display_formet()
                    display_formet_line()
                    k=1
                Display(expenses[i])                
        if(k==0):
            print(f"No expense found on date {vaild_date}")
        if k==1:
            display_formet_line() 
    
def ME():
    print("\n========== MONTHLY SUMMARY ==========\n")
    while True:
        try:
            month = input("Enter Month (YYYY-MM): ").strip()
            valid_month = datetime.strptime(month, "%Y-%m").strftime("%Y-%m")
            if valid_month > datetime.now().strftime("%Y-%m"):
                raise ValueError("Future date is not allowed! Enter today's or a past date.")
                
            break
        except ValueError as e:
            print(f"Error: {e}")
    total_expenses =  0
    total_transaction = 0
    category_spend ={}
    for i in range(len(expenses)):
        if expenses[i]["date"].startswith(valid_month):
            total_expenses +=expenses[i]["amount"]
            total_transaction += 1
            temp = expenses[i]["category"]
            category_spend[temp] = category_spend.get(temp,0)+expenses[i]["amount"]
    if(total_transaction == 0):
        print(f"\nNo transactions recorded for {valid_month}.")
    else:
        print(f"\n{'Total Expenses:':<15} : {total_expenses:<15.2f} ")
        print(f"\n{'Total Transactions:':<15} : {total_transaction:<15} ")
        print("\nCategory-wise Spending: ")
        for categ in category_spend:
            print(f"{categ:<15} : ₹{category_spend[categ]:<15.2f}")
def MB():
    print("\n========== MANAGE BUDGET ==========\n")
    print("1. Set Monthly Budget")
    print("2. View Current Budget")
    print("3. Back to Main Menu\n")

    while True:
        try:
            gt_choice = int(input("Enter your choice: "))
            if(gt_choice < 1 or gt_choice > 3):
                raise ValueError ("Please enter a choice between (1-3)")
            break
        except ValueError as e:
            print(f"Error: {e}")
    if gt_choice == 1:
        while True:
            try:
                dte = input("Enter Month (YYYY-MM): ")
                validdate = datetime.strptime(dte,"%Y-%m").strftime("%Y-%m")
                break
            except ValueError as e:
                print(f"Error :{e}")
        while True:
            try:
                budget = float(input("Enter Budget Amount: "))
                if not math.isfinite(budget) or budget <= 0:
                    raise ValueError ("Budget Amount should be Positive")
                break
            except ValueError as e:
                print(f"Error : {e}")
        budgets[validdate]=budget
        save_data()
        print("\nBudget Amount Added/Updated Successfully! ")
    if gt_choice == 2:
        print("\n========== BUDGET OVERVIEW ==========\n")
        while True:
            try:
                dte = input("Enter Month (YYYY-MM): ")
                validdate = datetime.strptime(dte,"%Y-%m").strftime("%Y-%m")
                break        
            except ValueError as e:
                print(f"Error :{e}")
        is_exist_budget = False
        for b in budgets:
            if(b == validdate):
                print(f"{'Month':<15} : {b:<15}")
                print(f"{'Monthly Budget':<15} : {budgets[b]:<15}")
                is_exist_budget = True
                break
        TotalSpent = 0
        if is_exist_budget:
            for i in range(len(expenses)):
                if expenses[i]["date"].startswith(validdate):
                    TotalSpent += expenses[i]["amount"]
            print(f"{'Total Spent':<15} : {TotalSpent:<15}")
            if TotalSpent == 0:
                print(f"{'Remaining Budget':<15} : {budgets[validdate]:<15}\n")     
                print(f"{'Budget Usage ':<15} : {"0%":<15}")
                print(f"{'Status':<15} : {'Within Budget':<15}")                
            elif budgets[validdate] >= TotalSpent:
                print(f"{'Remaining Budget':<15} : {(budgets[validdate]-TotalSpent):<15}\n")     
                print(f"{'Budget Usage ':<15} : {((TotalSpent*100)/budgets[validdate]):<15}")
                print(f"{'Status':<15} : {'Within Budget':<15}")
            elif budgets[validdate] < TotalSpent:
                print(f"{'Exceeded By ':<15} : {(TotalSpent-budgets[validdate]):<15}")  
                print(f"{'Budget Usage ':<15} : {((TotalSpent*100)/budgets[validdate]):<15}")
                print(f"{'Status':<15} : {'Budget Exceeded!':<15}")           
        else:
            print(f"You have not yet decided budget for month {validdate}")   
def EE():
    if not expenses:
        print("No expenses to export!")
        return

    with open("spendwise_expenses.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Title", "Category", "Amount","Date", "Payment Method", "Description"])
        for exp in expenses:
            writer.writerow([
                exp["expense_id"],
                exp["title"],
                exp["category"],
                exp["amount"],
                exp["date"],
                exp["payment_method"],
                exp["description"]
            ])    
        print("Expenses exported successfully to spendwise_expenses.csv!")

choice = 0
count = 100
load_data()
while choice != 8:
    print("========================================")
    print("               SPENDWISE                ")
    print("         STUDENT EXPENSE TRACKER        ")
    print("========================================")
    print("\nWelcome! Manage your money smartly.")
    print("\n--------------- MAIN MENU --------------")
    print("\n1. Add Expense")
    print("2. View All Expenses")
    print("3. Delete Expense")
    print("4. Search Expenses")
    print("5. Monthly Summary")
    print("6. Manage Budget")
    print("7. Export Expenses")
    print("8. Exit")
    print("\n----------------------------------------")
    max_attempts = 3
    for attempt in range(max_attempts):
        try:
            choice = int(input("\nEnter your choice:"))
            if(choice > 8 or choice <= 0):
                print("Choice must be between 1-8")
                continue

            break

        except ValueError:
            print("Number is not a Integer")

    else:
        print("Too many failed attempts! Exiting program.")
        choice = 8
    if(choice == 1):
        count = AE(count)
        save_data()
    elif(choice == 2):
        VE()
    elif(choice == 3):
        DE()
    elif(choice == 4):
        SE()
    elif choice == 5:
        ME()
    elif choice == 6:
        MB()
    elif choice == 7:
        EE()
    elif(choice == 8):
        print("\nThanks for using SpendWise")