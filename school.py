#Create a database file school.db
#
# create a table Student with fields roll_no(pk),name,age,gender,course,mark
#
# write a menu driven code
#
#                     1.Insert Student details
#                     2.Read all student details
#                     3.search a student by rollno
#                     4.update the mark of a student
#                     5.Delete a student record
#                     6.Exit

import sqlite3
con=sqlite3.connect('school.db')
print("database file created")

con.execute("""create table if not exists student(rollno int primary key,
                                     name varchar(20),
                                     age int,
                                     gender varchar(10),
                                     course varchar(20),
                                     mark int)""")

def insert_students():
    roll=int(input("enter roll no"))
    name=input("enter the name")
    age=int(input("enter the age"))
    gender=input("enter the gender")
    course=input("enter the course")
    mark=int(input("enter the mark"))

    con.execute("insert into student values(roll no,name,age,gender,course,mark values(?,?,?,?,?,?)",
                (roll, name, age, gender, course, mark))
    con.commit()
    print("data inserted")

def read_student():
   k= con.execute('select * from student')
   print(k.fetchall())

def search_student():
    r=int(input("enter roll number of student"))
    k=con.execute('select * from student where rollno=?',(r,))
    print(k.fetchall())


def update():
    r=int(input("enter rollnumber:"))
    m=int(input("enter the mark:"))
    k=con.execute('update student set mark=? where rollno=?',(m,r))
    con.commit()
    print("updated")

def delete():
   r=int(input("enter roll no:"))
   k=con.execute('delete from student where rollno=?',(r,))
   con.commit()
   print("deleted")

while(1):
    print("Menu-driven-DATABASE OPERATIONS")
    print('1.Insert Student details')
    print('2.Read all student details')
    print('3.search a student by roll no')
    print('4.update the mark of a student')
    print('5.Delete a student record')
    print('6.Exit')

    ch = int(input("Enter the choice"))
    if ch == 1:
        insert_students()
    elif ch == 2:
         read_student()
    elif ch == 3:
         search_student()
    elif ch == 4:
         update()
    elif ch == 5:
        delete()
    else:
        exit()
