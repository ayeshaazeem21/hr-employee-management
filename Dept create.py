#Creating DEPARTMENT TABLE
def createdepttabel():
    import mysql.connector as mys
    mycon=mys.connect(host ="localhost",user ="root",passwd ="nazeeya@123",database="Company")
    mycursor=mycon.cursor()
    query=("create table if not exists Department(DeptId int(11) primary key,\
           DepartmentName varchar(25),Location varchar(25),ManagerId int(11),\
           Description varchar(100));")
    mycursor.execute(query)
    print("Table created")
    mycon.close()
createadmintabel()
