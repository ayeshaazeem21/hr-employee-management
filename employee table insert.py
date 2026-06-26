def insert():
    import mysql.connector as mys
    mycon=mys.connect(host="localhost",user="root",passwd="nazeeya@123",database="Company")
    mycursor=mycon.cursor()
    ch="Yy"
    while ch in 'Yy':
        print("Employee Details Entry")
        eid=int(input("Enter the Employee Id:"))
        fna=input("Enter the Employee First Name:")
        lna=input("Enter the Employee Last Name:")
        em=input("Enter the email:")
        pn=int(input("Enter the phoneno:")
        doj=input("Enter the DOJ:")
        did=int(input("Enter the Department Id:"))
        Sa=int(input("Enter the Salary:"))
        mid=int(input("Enter the Manager Id:"))
        t=input("Enter the title:")
        q="insert into book values({},'{}','{}','{}',\
           {},'{}',{},{},{},'{}')".format(bn,bna,pr,aut,pub)
        mycursor.execute(q)
        mycon.commit()
        print(mycursor.rowcount,"Record Inserted")
        ch=input("Do you want to add records(y/n)?")
    else:
        mycon.close()
        return
insert()
