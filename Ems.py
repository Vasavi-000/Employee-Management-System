import sys
diction={101:{'name':'satya','age':27,'department':'HR','Salary':50000}}
def Menu_system(diction):
    print("1.Add Employees \n 2.View All Employees \n 3.Search for Employee \n 4.Exit")
    while(True):
       option=int(input("enter any option"))
       if(option==1):
            def add_employee():
                emp_id=int(input("enter the employee id"))
                if(emp_id in diction.keys()):
                    emp_id=int(input("enter new employee id"))
                name=input("enter employee name")
                age=int(input("enter age"))
                dept=input("enter the department")
                salary=int(input("enter the salary"))
                d={'name':name,'age':age,'department':dept,'Salary':salary}
                diction[emp_id]=d
            add_employee()
       elif(option ==2):
            def view_employee():
                 if not diction:
                    print("No employees available")
                 else:
                    print("{:<10} {:<5} {:<15} {:<10}".format("ID","Name","Age","Department","Salary"))
                    print("-"*60)
                    for emp_id,details in diction.items():
                        print("{:<10} {:<7} {:<15} {:<10}".format(emp_id,details["name"],details["age"],details["department"],details["Salary"]))
            view_employee()
       elif(option ==3):
            def search_employee():
                id1=int(input("Enter employee id"))
                if id1 not in diction.keys():
                    print("Employee not found")
                else:
                    print("{:<10} {:<7} {:<15} {:<10}".format(diction[id1]["name"],diction[id1]["age"],diction[id1]["department"],diction[id1]["Salary"]))
            search_employee()
       else: sys.exit()
Menu_system(diction)
