employees=[]
while True:
    print("-----Employee Management Sysytem-----")
    print("1.Add Employee")
    print("2.View Employees")
    print("3.Search Employee")
    print("4.Update Employee")
    print("5.Delete Employee")
    print("6.Exit")
    print("-----------------------------")
    choice=input("Enter your choice:")
    if choice=="1":
        emp_id=input("Enter employee Id:")
        duplicate=False
        for emp in employees:
            if emp["id"]==emp_id:
                duplicate=True
                break
        if duplicate:
             print("Employee ID already exists!")
        else:
            emp_name=input("Enter employee name:")
            emp_age=input("Enter employee age:")
            emp_role=input("Enter employee role:")
            employees.append({
                    "id":emp_id,
                    "name":emp_name,
                    "age":emp_age,
                    "role":emp_role
            })
            print("Employee added successfully!")   
    elif choice=="2":
        if len(employees)==0:
            print("No employees found.")
        else:
            print("\nEmployee List:")
            for emp in employees:
               print("----------------")
               print("ID:",emp["id"])
               print("Name:",emp["name"])
               print("Age:",emp["age"])
               print("Role:",emp["role"])
               print("---------------")

    elif choice=="3":
        search_id=input("Enter Employee ID to search:")
        found=False
        for emp in employees:
            if emp["id"]==search_id:
                print("\nEmployee Found")
                print("---------------")
                print("ID:",emp["id"])
                print("Name:",emp["name"])
                print("Age:",emp["age"])
                print("Role:",emp["role"])
                print("---------------")
                found=True
                break
        if not found:
            print("Employee not found!")

    elif choice=="4":
        emp_id=input("Enter Employee ID to update:")
        found=False
        for emp in employees:
            if emp["id"]==emp_id:
                found=True
                print("---------------")
                print("Updated Details")
                print("ID:",emp["id"])
                print("Name:",emp["name"])
                print("Age:",emp["age"])
                print("Role:",emp["role"])
                print("---------------")
        if not found:
            print("Employee not found!")

    elif choice=="5":
        emp_id=input("Enter employee ID to delete:")
        found=False
        for emp in employees:
            if emp["id"]==emp_id:
                employees.remove(emp)
                found=True
                print("Employee deleted successfully!")
                break
        if not found:
            print("Employee not found.")

    elif choice=="6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice.Please enter a number between 1 to 6.")


