#Creating ADMIN TABLE
def createadmintabel():
    import mysql.connector as mys
    mycon=mys.connect(host ="localhost",user ="root",passwd ="nazeeya@123")
    mycursor=mycon.cursor()
    mycursor.execute("Create database if not exists Company")
    mycursor.execute("use company")
    query=("create table if not exists Admin(AdminId int(11) primary key,AdminName varchar(20),\
          Password varchar(25));")
    mycursor.execute(query)
    print("Table created")
    mycon.close()
createadmintabel()
