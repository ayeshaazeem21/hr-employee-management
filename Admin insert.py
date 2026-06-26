#Creatingadminrecords
def admininsert():
    import mysql.connector as mys
    mycon=mys.connect(host="localhost",user="root",passwd="nazeeya@123",database="Company")
    mycursor=mycon.cursor()
    ch="Yy"
    while ch in 'Yy':
        print('Admin Details Entry')
        an=int(input("Enter the Admin No:"))
        ana=input("Enter the Admin Name:")
        pr=int(input('Enter the Password:'))
        q="insert into admin values({},'{}','{}')".format(an,ana,pr)
        mycursor.execute(q)
        mycon.commit()
        print(mycursor.rowcount,"Record Inserted")
        ch=input("Do you want to add records(y/n)?")
    else:
        mycon.close()
        return
admininsert()
