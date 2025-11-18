import sqlite3
con=sqlite3.connect('mydb.db')

#con.execute('create table person (name varchar(20),age int)')
#print("table created")

#insertion
#n=input("enter name")
#a=int(input("enter age"))

#con.execute('insert into person(name,age) values(?,?)',(n,a))
#con.commit()
#print("data inserted")

#read operation
n=input("enter name")
k=con.execute('select * from person where name=?',(n,))
print(k.fetchall())


