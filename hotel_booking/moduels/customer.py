from db import get_conn

class customer:
    def __init__(s,cid=None,cname=None,cphno=None,address=None):
        s.cid=cid
        s.cname=cname
        s.cphno=cphno
        s.address=address
    def add_cust(s):
        con=get_conn()
        mycursor=con.cursor()
        sql="insert into customer(cid,cname,cphno,address) values(%s,%s,%s,%s)"
        val=(s.cid,s.cname,s.cphno,s.address)
        mycursor.execute(sql,val)
        con.commit()
        mycursor.close()
        con.close()
    def display():
        con=get_conn()
        mycursor=con.cursor()
        mycursor.execute(f"select * from customer")
        rst=mycursor.fetchall()
        for i in rst:
            print(i)
        mycursor.close()
        con.close()
    def update_name(s,newname):
        con=get_conn()
        mycursor=con.cursor()
        sql="update customer set cname=%s where cid=%s"
        mycursor.execute(sql,(newname,s.cid))
        con.commit()
        print("updated")
        mycursor.close()
        con.close()
    def update_phno(s,newphno):
        con=get_conn()
        mycursor=con.cursor()
        sql="update customer set cphno=%s where cid=%s"
        mycursor.execute(sql,(newphno,s.cid))
        con.commit()
        mycursor.close()
        con.close()
    def update_address(s,newaddress):
        con=get_conn()
        mycursor=con.cursor()
        sql="update customer set address=%s where cid=%s"
        mycursor.execute(sql,(newaddress,s.cid))
        con.commit()
        mycursor.close()
        con.close()
    def delete(s):
        c=get_conn()
        mycursor=c.cursor()
        sql="delete from customer where cid=%s"
        mycursor.execute(sql,(s.cid,))
        c.commit()
        mycursor.close()
        c.close()




