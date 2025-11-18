import sqlite3
con=sqlite3.connect('company.db')
print("data base file created")

#sql_command="""create table  employee(empid int primarykey,name varchar(20),
#               age int,place varchar(20),salary int,gender varchar(20))"""
#con.execute(sql_command)
#print("table created")

#con.execute("""insert into employee(empid,name,age,place,salary,gender) values
 #                                  (101,'amal',23,'ekm',20000,'male'),
 #                                  (102,'arun',25,'tvm',30000,'male'),
 #                                  (103,'anu',24,'knr',50000,'female'),
         #                          (104,'sara',26,'kollam',30000,'female')""")
#con.commit()
#print("data inserted successfully")

#k=con.execute('select * from employee')   #all records with all attributes
#print(k.fetchall())

#k=con.execute('select empid,name,age,salary from employee')  #all records with specific attribute
#print(k.fetchall())

#record having empid=101
#k=con.execute('select * from employee where empid=101')
#print(k.fetchall())

#records having salary>30000
#k=con.execute('select * from employee where salary>30000')
#print(k.fetchall())

#record having place ekm
#k=con.execute('select * from employee where place="ekm"')
#print(k.fetchall())

# record having place other than ekm
#k=con.execute('select * from employee where place!="ekm"')
#print(k.fetchall())

#record having empid=101(return name,age, salary from employee)
#k=con.execute('select empid,name,age,salary from employee where empid=101')
#print(k.fetchall())

#limit and offset

#first row
#k=con.execute('select * from employee limit 1')
#print(k.fetchall())

#first 2 rows
#k=con.execute('select * from employee limit 2')
#print(k.fetchall())

#read 2 rows after skipping first row
#k=con.execute('select * from employee limit 2 offset 1')
#print(k.fetchall())

#read 2 rows after skipping first two rows
#k=con.execute('select * from employee limit 2 offset 2')
#print(k.fetchall())

#read 3 rows after skipping the first row
#k=con.execute('select * from employee limit 3 offset 1')
#print(k.fetchall())


#between
#records having salary between 30000 and 40000(including 30000 and 40000)

#k=con.execute('select * from employee where salary between 30000 and 40000')
#print(k.fetchall())

#records having age between 25 and 30
#k=con.execute('select * from employee where age between 25 and 30')
#print(k.fetchall())

#in
#records having salary value 30000/40000

#k=con.execute('select * from employee where salary in (30000 and 40000)')
#print(k.fetchall())

#k=con.execute('select * from employee where age in (25 and 30)')
#print(k.fetchall())

#like
# _ --->exactly one character
# % ---> 0 or more characters

#name starting with 'n'
#k=con.execute('select * from employee where name like "n%"')
#print(k.fetchall())

#records having 3 letters name starting with 'n'
#k=con.execute('select * from employee where name like "n__"')
#print(k.fetchall())

#records having place starting with 't'
#k=con.execute('select * from employee where place like "t%"')
#print(k.fetchall())

#records having place contains letter 'n'
#k=con.execute('select * from employee where place like "%n%"')
#print(k.fetchall())

#records having name contains 'n'
#k=con.execute('select * from employee where name like "%n%"')
#print(k.fetchall())

#records having 3 letter name contains 'n'
#k=con.execute('select * from employee where name like "_n_"')
#print(k.fetchall())

#aggregate functions

#k=con.execute('select sum(salary),avg(age),min(salary),max(salary),count(*) from employee')
#print(k.fetchall())

