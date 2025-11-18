import mysql.connector

#con=mysql.connector.connect(user="root",password="root",host="localhost")
#print(con)
#connecting to the mysql server
#c = con.cursor()   #creating cursor object for executing sq;commands

#c.execute('create database company')
#print("database file created")

con=mysql.connector.connect(user="root",password="root",host="localhost",database="company")
c=con.cursor()
#c.execute('''create table employee(empid int primary key,
 #         name varchar(10),age int,place varchar(20),
 #         gender varchar(20),salary int)''')

#print("table created successfully")

#c.execute('''insert into employee values(101,"arun",23,"ekm","male",250000),
#         (102,"amal",25,"tvm","male",300000),                 #static
 #        (103,"anu",28,"ekm","male",350000)''')
#con.commit()
#print("insert data successfully")

#c.execute('select * from employee')
#k=c.fetchall()
#print(k)

#dynamic
i=int(input("enter id"))
n=input("enter name")
a=int(input("enter age"))
p=input("enter place")
g=input("enter gender")
s=int(input("enter salary"))

c.execute('insert into employee values(%s,%s,%s,%s,%s,%s)',(i,n,a,p,g,s))
con.commit()
print("data inserted successfully")