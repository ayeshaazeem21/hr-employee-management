#admin.py
import mysql.connector as mys
mycon=mys.connect(host="localhost",user="root",passwd="nazeeya@123",database="Company")
mycursor=mycon.cursor()
def ADDEMPLOYEE():
    ch="Yy"
    while ch in 'Yy':
        print("Add Employee Details ")
        eid=int(input("Enter the Employee Id:"))
        fna=input("Enter the Employee First Name:")
        lna=input("Enter the Employee Last Name:")
        em=input("Enter the email:")
        pn=int(input("Enter the phoneno:"))
        doj=input("Enter the DOJ:")
        did=int(input("Enter the Department Id:"))
        sa=int(input("Enter the Salary:"))
        mid=int(input("Enter the Manager Id:"))
        p=input("Enter the Position:")
        q="insert into employee values({},'{}','{}','{}',\
           {},'{}',{},{},{},'{}')".format(eid,fna,lna,em,pn,doj,did,sa,mid,t)
        mycursor.execute(q)
        mycon.commit()
        print(mycursor.rowcount,"Record Inserted")
        ch=input("Do you want to add records(y/n)?")

def DISPLAYEMPLOYEE():
    import mysql.connector as mys
    mycon=mys.connect(host ="localhost",user ="root",passwd ="nazeeya@123",database="Company")
    mycursor=mycon.cursor()
    mycursor.execute("select * from employee")
    data=mycursor.fetchall()
    if mycursor.rowcount>1:
        print("EmpId\tFirstname\tLastname\t\temail\t\t\tPhoneno\t\t    DOJ\t\tDeptId\t  Salary   ManagerId\tPosition")
        print("_______________________________________________________________________________________________________________________________________________________________")
        for i in data:
            print(i[0], '\t', i[1].ljust(10), '\t', i[2].ljust(10), '\t', i[3].ljust(30), i[4].ljust(15),' ', i[5], '\t', i[6], '\t  ', i[7], '   ', i[8], '\t', i[9])
    else:
        print("No records")
        mycon.close()

def UPDATEEMPLOYEE():
    import mysql.connector as mys
    mycon=mys.connect(host="localhost",user="root",password="nazeeya@123",database="Company")
    mycursor=mycon.cursor()
    eid=int(input("Enter EmpId to update :"))
    mycursor.execute("select * from employee where EmpId={}".format(eid))
    data=mycursor.fetchone()
    if data!=None:
        fna=input("Enter Employee First Name:")
        lna=input("Enter the Employee Last Name:")
        em=input("Enter the email:")
        pn=int(input("Enter the phoneno:"))
        doj=input("Enter the DOJ:")
        did=int(input("Enter the Department Id:"))
        sa=int(input("Enter the Salary:"))
        mid=int(input("Enter the Manager Id:"))
        p=input("Enter the Position:")
        mycursor.execute("update employee set FirstName='{}',LastName='{}',Email='{}',Phoneno={},DOJ='{}',DepartmentId={},Salary={},ManagerId={},Position='{}' where EmpId={}".format(fna,lna,em,pn,doj,did,sa,mid,p,eid))
        mycon.commit()
        print('Record Updated')
    else:
        print('No such data exsits')

def DELETEEMPLOYEE():
    bn=int(input("Enter the Employee No to delete:"))
    q="delete from employee where empid={}".format(bn)
    mycursor.execute(q)
    if mycursor.rowcount==0:
        print("No rows deleted")
    else:
        print(mycursor.rowcount,'records deleted')
        mycon.commit()   
    

    
