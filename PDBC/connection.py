# import mysql.connector
# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Anji8239@",
#     database='orders101',
   
# )
# query="create table table1(id int,name VARCHAR(50),age int)"
# cursor1=conn.cursor()
# cursor1.execute(query)
# print("Table created successfully")
# cursor1.close()
# conn.close()


#values insert in table only more values using executemany method 
# import mysql.connector
# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Anji8239@",
#     database='orders101',
   
# )
# cursor1=conn.cursor()
# query="insert into table1(id,name,age) values(%s,%s,%s)"

# data=[(2,'kalpana',23),(3,'anji',24),(4,'sai',25),(5,'sai',26),(6,'sai',27),(7,'sai',28),(8,'sai',29),(9,'sai',30),(10,'sai',31)]
# cursor1.executemany(query,data)
# conn.commit()
# print("inserted successfully")
# cursor1.close()
# conn.close()


#values insert in table only one using execute method 
# import mysql.connector
# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Anji8239@",
#     database='orders101',
   
# )
# cursor1=conn.cursor()
# query="insert into table1(id,name,age) values(%s,%s,%s)"

# data=(2,'kalpana',23)
# cursor1.execute(query,data)
# conn.commit()
# print("inserted successfully")
# cursor1.close()
# conn.close()



" "

# data fetch from table using fetchall method
# import mysql.connector
# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Anji8239@",
#     database='orders101',
   
# )
# cursor1=conn.cursor()
# query="select * from table1"
# cursor1.execute(query)
# data=cursor1.fetchall()
# for roew in data:
#     print(roew)

# print("inserted successfully")
# cursor1.close()
# conn.close()

# data get from table using fetchone method
# import mysql.connector
# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Anji8239@",
#     database='orders101',
   
# )
# cursor1=conn.cursor()
# query="select * from table1"
# cursor1.execute(query)
# data=cursor1.fetchone()
# for roew in data:
#     print(roew)

# print("inserted successfully")
# cursor1.close()
# conn.close()


