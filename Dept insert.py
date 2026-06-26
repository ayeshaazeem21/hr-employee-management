#IDEPARTMENT TABLE
def insertdepttabel():
    import mysql.connector as mys
    mycon=mys.connect(host ="localhost",user ="root",passwd ="nazeeya@123",database="Company")
    mycursor=mycon.cursor()
    ch="yY"
    while ch in "Yy":
        did=int(input("Enter DeptID:"))
        Dna=input("Enter the DeptName:")
        lo=input("Enter the location:")
        mid=int(input("Enter ManagerID:"))
        des=input("Enter comp description:")
        q="insert into department values({},'{}','{}',{},'{}')".format(did,Dna,lo,mid,des)
        mycursor.execute(q)
        mycon.commit()
        print(mycursor.rowcount,"Record Inserted")
        ch=input("Do you want to add records(y/n)?")
    else:
        mycon.close()
        return
insertdepttabel()
        
        
