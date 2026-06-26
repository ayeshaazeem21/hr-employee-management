print("	EMPLOYEE HR DATABASE")
print("__________________________________")


import mysql.connector as mys
mycon=mys.connect(host="localhost",user="root",password="nazeeya@123")
mycursor=mycon.cursor()
mycursor.execute("use company")
import datetime
import admin
import employee
import sys

def main():
    while True:
        print('\nMENU')
        print("_______")
        print("\n1.Admin")
        print("2.Employee")
        print("3.Exit")
        ch=int(input("\nSelect who you are:"))
        if ch==1:
            ad_no=int(input("\nEnter the AdminId:"))
            q="select * from admin where adminid={}".format(ad_no)
            mycursor.execute(q)
            d=mycursor.fetchone()
            if d==None:
                print("Wrong AdminId")
                main()
            else:
                p=input("Enter the password:")
                q="select password from admin where adminid={}".format(ad_no)
                mycursor.execute(q)
                d=mycursor.fetchone()
                for i in d:
                    x=i
                    if i==p:
                        print("\nLogin successful")
                        print("\nWELCOME")
                        while True:
                            print('\nMENU')
                            print(' 	')
                            print("\n1.Add an employee")
                            print("2.Display employee list")
                            print("3.Delete an employee")
                            print("4.Update employee list")
                            print("5.Exit")
                            s=int(input("\nEnter the choice:"))
                            if s==1:
                                admin.ADDEMPLOYEE()
                            elif s==2:
                                admin.DISPLAYEMPLOYEE()
                            elif s==3:
                                admin.DELETEEMPLOYEE()
                            elif s==4:
                                admin.UPDATEEMPLOYEE()
                            elif s==5:
                                break
                            else:
                                print("\nInvalid choice")
                                main()
        elif ch==2:
            while True:
                print('\nMENU')
                print(' 	')
                print("\n1.Display according to Employee ID")
                print("2.Display according to First Name")
                print("3.Display according to Last Name")
                print("4.Display according to Department Name")
                print("5.Exit")
                cho=int(input("\nEnter the choice:"))
                if cho==1:
                    employee.displayempid()
                elif cho==2:
                    employee.displayfirstname()
                elif cho==3:
                    employee.displaylastname()
                elif cho==4:
                    employee.displaydeptname()
                elif cho==5:
                    break
                else:
                    print("\nInvalid choice")
                    main()
        elif ch==3:
            print("\nTHANK YOU")
            sys.exit()
        else:
            print("\nInvalid choice")
            main()


main()

