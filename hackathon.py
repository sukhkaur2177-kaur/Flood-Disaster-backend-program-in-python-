import mysql.connector as sqltor

# ---------------- Database Connection ----------------
mycon = sqltor.connect(host="localhost", user="root", password="sukh")
cursor = mycon.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS FLOOD_VICTIMS")
cursor.execute("USE FLOOD_VICTIMS")

cursor.execute("""CREATE TABLE IF NOT EXISTS SURVIVORS(
    Name CHAR(20),
    NumberOfFamilyMembers INT,
    SpecificRequirement CHAR(100),
    HouseDamages CHAR(100),
    CurrentStatus CHAR(20),
    Finance INT )""")

cursor.execute("""CREATE TABLE IF NOT EXISTS VOLUNTEER(
    Name CHAR(20),
    City CHAR(20),
    Adhaar_No BIGINT,
    Phone_no BIGINT,
    email_id CHAR(100))""")

# ---------------- Admin Function ----------------
def admin():
    print("**********AQUA GUARDIANS ADMIN PAGE***********")
    choice = int(input("1. Fetch Victim's Data \n2. Fetch Volunteer's Data \n 3.Delete Victim's data \n4.Exit \nEnter your choice: "))

    if choice == 1:
        print("\n--- Admin Search: Victim by Name ---")
        name = input("Enter victim's name: ")
        cursor.execute("SELECT * FROM SURVIVORS WHERE Name LIKE %s", ("%" + name + "%",))
        records = cursor.fetchall()

        if not records:
            print(" No records found for this name.")
        else:
            for row in records:
                print(f"\nName: {row[0]}")
                print(f"Family Members: {row[1]}")
                print(f"Requirement: {row[2]}")
                print(f"Damages: {row[3]}")
                print(f"Status: {row[4]}")
                print(f"Financial Help: ₹{row[5]}")
                print("-" * 30)

    elif choice == 2:
        cursor.execute("SELECT * FROM VOLUNTEER")
        records = cursor.fetchall()

        if not records:
            print(" No volunteers found.")
        else:
            for row in records:
                print(f"\nName: {row[0]}")
                print(f"City: {row[1]}")
                print(f"Aadhar No: {row[2]}")
                print(f"Phone: {row[3]}")
                print(f"Email: {row[4]}")
                print("-" * 30)
    elif choice==3:
        admin_del()

    menu()

# ---------------- Admin Login ----------------
def admin_login():
    print("\n********** ADMIN LOGIN **********")
    username = input("Enter Admin Username: ")
    password = input("Enter Admin Password: ")

    # You can change these credentials
    if username == "admin" and password == "1234":
        print(" Login Successful!\n")
        admin()
    else:
        print(" Invalid username or password. Access Denied.\n")

#Deleting data of victim by admin-----
def admin_del():
    print("------------Data deletion------------")
    choice=int(input("How many data do you want to delete? "))
    for i in range(choice):
        name=input("Enter Name of survivor to delete data: ")
        delete_query="Delete from SURVIVORS where Name=%s"
        value=(name,)
        cursor.execute(delete_query,value)
        mycon.commit()
        if cursor.rowcount>0:
            print(cursor.rowcount,"record(s) deleted successfully")
        else:
            print("No record found ")





# ---------------- Victim Registration ----------------
def victim():
    print("!!!!SORRY TO HEAR THAT YOU HAD TO SUFFER!!!!")
    choice = int(input("1. Do you need help? \n2. You want to help others? \nEnter your choice: "))

    if choice == 1:
        print("\n--- Flood Victim Registration ---")
        name = input("Enter your name: ")
        family_members = int(input("Enter number of family members: "))
        requirement = input("Enter your specific requirement: ")
        damages = input("Enter details of house damages: ")
        status = input("Enter your current status (e.g., Safe, Injured, Missing): ")
        finance = int(input("Enter required financial help (in ₹): "))

        Query = """INSERT INTO SURVIVORS
           (Name, NumberOfFamilyMembers, SpecificRequirement, HouseDamages, CurrentStatus, Finance)
           VALUES (%s, %s, %s, %s, %s, %s)"""
        values = (name, family_members, requirement, damages, status, finance)
        cursor.execute(Query, values)
        mycon.commit()

        print(" Victim data inserted successfully!")
    else:
        print("**** OOPS! YOU ARE ON THE WRONG PAGE****")
        choose = input("Do you want to exit this page? y/n:  ")
        if choose.lower() == "y":
            print("You are back on the previous page.")
            menu1()

# ---------------- Volunteer Registration ----------------
def volunteer():
    choice = input("Do you want to be a volunteer in this mission? y/n \nEnter your choice: ")
    if choice.lower() == "y":
        print("WE ARE PROUD OF YOU!!! \nENTER YOUR DETAILS BELOW: ")
        print("\n--- Volunteer Registration ---")
        name = input("Enter your name: ")
        city = input("Enter your city: ")
        adhaar = int(input("Enter your Aadhar number: "))
        phone = int(input("Enter your phone number: "))
        email = input("Enter your email ID: ")

        query = """INSERT INTO VOLUNTEER
           (Name, City, Adhaar_No, Phone_no, email_id)
           VALUES (%s, %s, %s, %s, %s)"""
        values = (name, city, adhaar, phone, email)
        cursor.execute(query, values)
        mycon.commit()

        print(" Volunteer data inserted successfully!")

# ---------------- User Menu ----------------
def menu1():
    print("**********AQUA GUARDIANS**********")
    print("WE ARE HERE TO HELP!")
    print("TOGETHER WE CAN CHANGE THE CONDITION OF PUNJAB!!")
    print("Choose the option below: \n1. Are you a flood victim? \n2. Do you want to serve as an Aqua Guardian?")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        victim()
    elif choice == 2:
        volunteer()

# ---------------- Main Menu ----------------
def menu():
    print("WELCOME TO THE PAGE")
    choice = int(input("1. Are you Admin \n2. Others \n3. Exit \nEnter your choice: "))
    if choice == 1:
        admin_login()
    elif choice == 2:
        menu1()
    else:
        print("Thanks for visiting!!!!")
        exit()
# ---------------- Run Program ----------------
menu()

cursor.close()
mycon.close()

print(" Code run successfully!!!!")
