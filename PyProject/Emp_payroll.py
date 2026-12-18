
employees = []
def add_employee():
    empid= input("Enter employee id : ")
    empname= input("Enter employee name : ")
    empdep= input("Enter employee department : ")
    empsal= int(input("Enter employee salary : "))

    emp= {"id":empid,
        "name":empname,
        "department":empdep,
        "salary":empsal}

    employees.append(emp)
    print("Employee added successfully!")

def display_employees():

    if len(employees) == 0:
        print("No employee records found!")
        return

    print("\n========== EMPLOYEE RECORDS ==========")

    for employee in employees:

        print("--------------------------------------")

        print(f"Employee ID: {employee['id']}")
        print(f"Name: {employee['name']}")
        print(f"Department: {employee['department']}")
        print(f"Basic Salary: Rs. {employee['salary']}")

        print("--------------------------------------")

def search_employee():
    search_id = input("Enter Employee id to search : ")
    for emp in employees:
        if emp["id"] == search_id:

            print("\n Employee Found!")
            print("ID:", emp["id"])
            print("Name:" , emp["name"])
            print("Department:",emp["department"])
            print("Salary:",emp["salary"])

            return
    print("Employee not found")

def update_employee():
    update_id = input("enter employee id you want to update : ")

    for employee in employees:
        if employee["id"]== update_id : 
            print("1. Update Name")
            print("2. Update Department")
            print("3. Update Salary")


            choice = input("Enter choice : ")
            if choice == "1":
                new_name=input("enter new name : ")
                employee["name"] = new_name

            elif choice== "2":
                new_dep = input("Enter new department : ")
                employee["department"]=new_dep

            elif choice== "3":
                new_sal= input("Enter new salary : ")
                employee["salary"]= new_sal

            else:
                print("Invalid choice !")
            return

def delete_employee():
    del_id=input("enter  id to delete : ")

    for employee in employees:
        if employee["id"]==del_id:
            employees.remove(employee)
            print("employee deleted successfully ! ")
            return
    print("emp not found ! ")

def calculate_salary(salary):

    hra = salary*0.20
    da = salary*0.10
    pf = salary*0.12
    od = salary*0.05

    gsal = salary + hra + da
    nsal = gsal - pf - od

    return gsal , nsal 

def employee_salary():
    search_id = input("enter id to calculate salary  : ")

    for employee in employees:
        if employee["id"]==search_id:

            salary = employee["salary"]
            gsal , nsal = calculate_salary(int(salary))

            print("\n_____ SALARY DETAILS ______")
            print("Employee Name:", employee["name"])
            print("Basic Salary:", salary)
            print("Gross Salary:", gsal)
            print("Net Salary:", nsal)

            return
    print("emp not found")

def payroll():
    if len(employees) == 0:
        print("No record found!!")
        return
    print("\n ======PAYROLL REPORT=======")

    for employee in employees:
        salary = employee["salary"]
        gross,net= calculate_salary(int(salary))

        print("-------------------------------------------")
        print(f"Employee id : {employee["id"]}")
        print(f"Name  : {employee["name"]}")
        print(f"Department : {employee["department"]}")
        print(f"Salary {employee["salary"]}")
        print(f"Gross Salary : {gross}")
        print(f"Net Salary : {net}")

    print("================================")

def salary_analysis():
    total_net = 0
    avg_net = 0
    for employee in employees:
        salary = employee["salary"]
        gross,net=calculate_salary(int(salary))

        total_net = total_net + net
        
    avg_net = total_net/len(employees)
    print("Total Net Payroll:", total_net)
    print("Average Net Salary:", avg_net)

def comparison():
    highest_employee = employees[0]
    lowest_employee = employees[0]

    for employee in employees:
         gross,net = calculate_salary(employee["salary"])
         hgross, highest_net = calculate_salary(highest_employee["salary"])
         lgross, lowest_net = calculate_salary(lowest_employee["salary"])

         if net > highest_net:
            highest_employee = employee

         if net < lowest_net:
            lowest_employee = employee
    salary_analysis()
    print("Highest Paid:", highest_employee["name"])
    print("Lowest Paid:", lowest_employee["name"])

def arrange():
   for i in range(len(employees)):
       for j in range(len(employees)-1):
         
         hgross, net1 = calculate_salary(employees[j]["salary"])
         lgross, net2 = calculate_salary(employees[j+1]["salary"])

         if net1 < net2:
            employees[j], employees[j + 1] = employees[j + 1], employees[j]

   print("Employees sorted by net salary (highest to lowest)!")

   for employee in employees:
        _, net = calculate_salary(employee["salary"])
        print(employee["name"], ":", net)

def main():
    while(True):
        print("\n+++++++++++++ PAYROLL SYSTEMMM ++++++++++++++")
        print("1. ADD EMPLOYEE")
        print("2. DISSPLAY EMPLOYEES")
        print("3. SEARCH EMPLOYEE ")
        print("4. UPDATE EMPLOYEE")
        print("5. DELETE EMPLOYEE")
        print("6. CALCULATE SALARY")
        print("7. PAYROLL REPORT")
        print("8. SALARY ANALYSIS")       
        print("9. SORT EMPLOYEES")
        print("O. Exit")

        choice = input("Enter your choice : ")

        if choice== "1":
            add_employee()
        elif choice=="2":
            display_employees()
        elif choice=="3":
            search_employee()
        elif choice=="4":
            update_employee()
        elif choice=="5":
            delete_employee()   
        elif choice=="6":
            employee_salary()
        elif choice=="7":
            payroll()
        elif choice=="8":
            comparison()
        elif choice=="9":
            arrange() 
        elif choice=="0":
            print("Thank you for using Employee Payroll System!")
            break

        else :
             print("Invalid choice! Please try again.")

main()