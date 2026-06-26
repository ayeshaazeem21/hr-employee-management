#employee.py
import mysql.connector as mys
mycon=mys.connect(host="localhost",user="root",passwd="nazeeya@123",database="Company")
mycursor=mycon.cursor()
def displayempid():
    n=int(input("Enter employee id:"))
    q="select EmpId,Firstname,Lastname,Position,Email,DepartmentName,\
       Departmentid from employee natural join department where EmpId={}".format(n)
    mycursor.execute(q)
    data=mycursor.fetchall()
    print("EMPID",'\t',"FIRSTNAME",'\t',"LASTNAME",'\t\t',"EMAIL",'\t\t\t',"DEPARTMENTNAME",'\t',"DEPARTMENTID",'\t',"POSITION")
    print("_____________________________________________________________________________________________________________________________")
    for i in data:        
        print(i[0],'\t',i[1],'\t',i[2],'\t\t',i[4],'\t ',i[5],'\t\t\t',i[6],'\t',i[3])

def displayfirstname():
    f=input("Enter first name:")
    q="select EmpId,Firstname,Lastname,Position,Email,DepartmentName,\
       Departmentid from employee natural join department where \
       Firstname='{}'".format(f)
    mycursor.execute(q)
    data=mycursor.fetchall()
    print("EMPID",'\t',"FIRSTNAME",'\t',"LASTNAME",'\t\t',"EMAIL",'\t\t\t',"DEPARTMENTNAME",'\t',"DEPARTMENTID",'\t',"POSITION")
    print("_____________________________________________________________________________________________________________________________")
    for i in data:        
        print(i[0],'\t',i[1],'\t',i[2],'\t\t',i[4],'\t ',i[5],'\t\t\t',i[6],'\t',i[3])


def displaylastname():
    l=input("Enter last name:")
    q="select EmpId,Firstname,Lastname,Position,Email,DepartmentName,\
       Departmentid from employee natural join department where \
       Lastname='{}'".format(l)
    mycursor.execute(q)
    print("EMPID",'\t',"FIRSTNAME",'\t',"LASTNAME",'\t\t',"EMAIL",'\t\t\t',"DEPARTMENTNAME",'\t',"DEPARTMENTID",'\t',"POSITION")
    print("_____________________________________________________________________________________________________________________________")
    data=mycursor.fetchall()
    for i in data:        
        print(i[0],'\t',i[1],'\t',i[2],'\t\t',i[4],'\t ',i[5],'\t\t\t',i[6],'\t',i[3])
    
    
def displaydeptname():
    n=input("Enter department name:")
    q="select EmpId,Firstname,Lastname,Position,Email,DepartmentName,\
       Departmentid from employee natural join department where \
       DepartmentName='{}'".format(n)
    mycursor.execute(q)
    data=mycursor.fetchall()
    print("EMPID",'\t',"FIRSTNAME",'\t',"LASTNAME",'\t\t',"EMAIL",'\t\t\t',"DEPARTMENTNAME",'\t',"DEPARTMENTID",'\t',"POSITION")
    print("_____________________________________________________________________________________________________________________________")
    for i in data:        
        print(i[0],'\t',i[1],'\t',i[2],'\t\t',i[4],'\t ',i[5],'\t\t\t',i[6],'\t',i[3])



    
    
