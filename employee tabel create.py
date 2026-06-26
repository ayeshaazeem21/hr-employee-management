def employeecreate():
    import mysql.connector as mys
    mycon=mys.connect(host ="localhost",user ="root",passwd ="nazeeya@123",database="Company")
    mycursor=mycon.cursor()
    mycursor.execute("use Create")
    query=("create table if not exists Employee(EmpId int(11) primary key,\
            Firstname varchar(25),Lastname varchar(25),Email varchar(30),\
            Phoneno int(25),DOJ date,Departmentid int(11),Salary int(10),\
            ManagerId int(11),Position varchar(25));")
    mycursor.execute(query)
    print("Table created")
    mycon.close()
employeecreate()
