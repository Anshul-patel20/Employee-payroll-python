import AddEmp

def show_emp():
    for i in range(0,len(AddEmp.empid)):
        print("Employee id : ",AddEmp.empid[i])
        print("Employee name : ",AddEmp.emp_name[i])
        print("Employee  : ",AddEmp.empdep[i])
        print("Employee  : ",AddEmp.empsal[i])

show_emp()