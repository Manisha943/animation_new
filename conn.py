# import sqlite3
# conn=sqlite3.connect("dbdata.db")
# print("data connection established")
# conn.close()

# exception handling: try and except is used so that program donot break

# try: 
#     conn=sqlite3.connect("dbdata.db")
#     print("data connection established")
# except sqlite3.error as e:
#     print(e)

# insert data:

# import sqlite3
# try:
#     with sqlite3.connect("dbdata.db") as conn:
#         cmd="insert into empdataa values(1,'manisha','sales',45000)"
#         conn.execute(cmd)
#         conn.commit
#         print("data inserted successfully")
# except sqlite3.error as e:
#     print(e)        

# import sqlite3
# try:
#     with sqlite3.connect("dbdata.db") as conn:
#         cmd="insert into empdataa values(?,?,?,?)"
#         lst=input("enter empno,empname,empdept,empsal").split(",")
#         conn.execute(cmd,((int)(lst[0]),lst[1],lst[2],(int)(lst[3])))
#         conn.commit()
#         print("data inserted successfully")
# except sqlite3.Error as e:
#     print(e) 

import sqlite3
try:
    with sqlite3.connect("dbdata.db") as conn:
        cmd="select * from empdataa"
        cursor=conn.execute(cmd).fetchall()
        print(cursor)
        for row in cursor:
            print(row[0],"\t",row[1],"\t",row[2],"\t",row[3])

#         cmd="insert into empdataa values(?,?,?,?)"
#         lst=[(3,'atul','sales',30000),
#              (4,'amul','finance',35000),
#              (5,'aryan','sales',39000)]
#         conn.executemany(cmd,lst)
#         conn.commit()
#         print("data inserted successfully")
except sqlite3.Error as e:
    print(e) 


