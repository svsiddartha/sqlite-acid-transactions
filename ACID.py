import sqlite3
from tabulate import tabulate
db = "bank.db"
con = sqlite3.connect(db)
cur = con.cursor()
cur.execute("create table accounts(id INTEGER PRIMARY KEY autoincrement,name text not null,balance real check(balance>=0))")

lst = []
sql = "insert into accounts(name,balance) values(?,?)"
for i in range(3):
  name = input("enter name : ")
  balance = float(input("enter balance : "))
  lst.append((name,balance))

cur.executemany(sql,lst)
con.commit()
cur.execute("select * from accounts")
results = cur.fetchall()
headers = [col[0] for col in cur.description]
print(tabulate(results,headers=headers,tablefmt="fancy_grid"))

#------------------atomicity--------------------
#performing two or more DML queries at same time,if all queries must be execute or none of queries execute.
try:
  print("money transfer one account to another")
  name = input("enter name of account holder : ")
  debt_amount = float(input("enter amount to transfer : "))
  cur.execute("select balance from accounts where name = ?",(name,))
  res = cur.fetchone()
  print(res)
  user_amount,=res
  print(user_amount)
  if user_amount < debt_amount:
    raise Exception("!..Insufficent balance")
  name1 = input("enter name of account holder to transfer : ")
  cur.execute("update accounts set balance = balance - ? where name = ?",(debt_amount,name))
  debt_check = cur.rowcount
  cur.execute("update accounts set balance = balance + ? where name = ?",(debt_amount,name1))
  credit_check = cur.rowcount
  if debt_check != 1 or credit_check != 1:
    raise Exception("!..Transaction failed")
  con.commit()
  print("transaction sucessfull..!")

except Exception as e:
  con.rollback()
  print(e)

cur.execute("select * from accounts")
results = cur.fetchall()
headers = [col[0] for col in cur.description]
print(tabulate(results,headers=headers,tablefmt="fancy_grid"))


#-----------------------consistency-----------------------
# when an transaction is commited or roll back the its very important that to the transaction keep database consistence

cur.execute("select * from accounts")
results = cur.fetchall()
headers = [col[0] for col in cur.description]
print(tabulate(results,headers=headers,tablefmt="fancy_grid"))
cur.execute("insert into accounts(name,balance) values(?,?)",('shanthi',60000))
con.commit()
print("data inserted and saved")


#----------------------Isolation------------------------
#isolation will be held two or more transaction is happening concurrenty on same table

con1 = sqlite3.connect(db)
con2 = sqlite3.connect(db)
cur1 = con1.cursor()
cur2 = con2.cursor()

#-------"preforming deletion operation with firt object")-------
cur1.execute("delete from accounts where id = ?",(2,))
#---------"deletion operation performed but still not commited"-------
#---------"fetching all details using another object before commit the deletion operation is still on performing now both first object and second object performing their transaction con-currenty"--------
cur2.execute("select * from accounts")
results = cur2.fetchall()
headers = [col[0] for col in cur2.description]
print(tabulate(results,headers=headers,tablefmt="fancy_grid"))
print("fetching all details using second object")

con1.commit()
cur2.execute("select * from accounts")
print("fetching all records using second object after first object is commited")
results = cur2.fetchall()
headers = [col[0] for col in cur2.description]
print(tabulate(results,headers=headers,tablefmt="fancy_grid"))

#--------------------Durability-------------------------
#when the compeletion of perform operations the data or records will be saved premenently,and the operations can be resumed from any where because the data have stored.

cur.execute("insert into accounts(name,balance) values(?,?)",("kanth",8700.87))
con.commit()

cur.execute("select * from accounts")
results = cur.fetchall()
headers = [col[0] for col in cur.description]
print(tabulate(results,headers=headers,tablefmt="fancy_grid"))
