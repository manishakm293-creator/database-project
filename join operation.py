import mysql.connector
#con=mysql.connector.connect(user="root",password="root",host="localhost")
#c=con.cursor()
#c.execute('create database shop')
#print("database file created")

con=mysql.connector.connect(user="root",password="root",host="localhost",database='shop')
c=con.cursor()
#c.execute('create table product(pid int primary key,pname varchar(20),place int)')
#print("table1 created")
#c.execute('''create table Order_details(order_id int primary key,pid int,quantity int,ordered_date date,
       #                                 foreign key(pid) references product(pid))''')
#print("table12created")

c.execute('insert into product values(1,"ProductA",200),(2,"ProductB",500),(3,"ProductC",1000),(4,"ProductD",3000)')
c.execute('insert into order_details values(100301,2,2,"2025-10-12"),(100302,3,4,"2025-10-16")')
con.commit()
print('data inserted successfully')

