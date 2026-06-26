def DISPLAYEMPLOYEE():
    mycursor.execute("select * from employee")
    data=mycursor.fetchall()
    if mycursor.rowcount>1:
        print("EmpId\tFirstname\tLastname\temail\t\tPhoneno\tDOJ\t\tDeptId\tSalary\tManagerId\tPosition" )
        print("_______________________________________________________________________________________________")
        for i in data:
              print(i[0],'\t',i[1].ljust(10),'\t',i[2].ljust(10),'\t',i[3].ljust(10)\
                    ,'\t',i[4],'\t',i[5],'\t',i[6],'\t',i[7],'\t',i[8],'\t\t',i[9])
    else:
        print("No records")
        mycon.close()
DISPLAYEMPLOYEE()
