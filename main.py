import csv
import datetime
import os

def entry(expense):
    if expense==1:
        date=input("Enter the date in YYYY-MM-DD fomrat: ")
    elif expense==2:
        date=datetime.date.today()
    category=int(input("\nSelect the category of expense(1-6)-\n1. Food\n2. Travel\n3. Protein shake\4. Entertainment\n5. Orders\n6. Other\nOption: "))
    if category==1:
        cat="Food"
    elif category==2:
        cat="Travel"
    elif category==3:
        cat="Protein shake"
    elif category==4:
        cat="Entertainment"
    elif category==5:
        cat="Orders"
    elif category==6:
        cat=input("\nEnter the category: ")
    else:
        print("Invalid option")
        return
    description=input("\nEnter the description: ")
    amount=int(input("\nEnter the amount: "))
    payment_method=int(input("\nSelect the payment method(1-3)\n1. Cash\n2. UPI\n3. Other\nOption: "))
    if payment_method==1:
        method="Cash"
    elif payment_method==2:
        method="UPI"
    elif payment_method==3:
        method=input("Enter the payment method: ")
    else:
        print("Invalid option")
        return
    data={"Date":date,"Category":cat,"Description":description,"Amount":amount,"Payment_Method":method}
    csv_writer.writerow(data)

def add_expense():
    while(1):
        expense=int(input("\n\nSelect the time of expense(1-3)-\n1. Postdated expense\n2. Today's expense\n3. Back\nOption: "))
        if expense==1 or expense==2:
            entry(expense)
        elif expense==3:
            break
        else:
            print("Select a value between 1 and 3")

def monthly_summary():


def category_summary():


def payment_summary():
    

with open("data.csv","a+",newline="") as csvfile:
    fieldnames=["Date","Category","Description","Amount","Payment_Method"]
    csv_reader=csv.reader(csvfile)
    csv_writer=csv.DictWriter(csvfile,fieldnames=fieldnames)
    if os.path.getsize("data.csv")==0:
        csv_writer.writeheader()
    while(1):
        option=int(input("\n\nSelect one of the given options(1-3)-\n1. Enter new expenses\n2. View summaries\n3. Exit\nOption: "))
        if option==1:
            add_expense()

        elif option==2:
            while(1):
                summary=int(input("\n\nWhich summary do you  want to see(1-4)-\n1. Monthly summary\n2. Category type summary\n3. Payment method summary\n4. Back\nOption: "))
                if summary==1:
                    monthly_summary()
                elif summary==2:
                    category_summary()
                elif summary==3:
                    print()
                elif summary==4:
                    payment_summary()
                else:
                    print("Select a value between 1 and 4")
        elif option==3:
            break
        else:
            print("Select a value between 1 and 3")