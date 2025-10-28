from db import get_conn
from utility import helper

class rooms:
    def __init__(s,rid=None,rno=None,rtype=None,ac=None,price=None,rstatus=None):
        s.rid=rid
        s.rno=rno
        s.rtype=rtype
        s.ac=ac
        s.price=price
        s.rstatus=rstatus
    def add_rooms(s):
        con=get_conn()
        mycursor=con.cursor()
        sql="insert into rooms(rno,rtype,ac,price,rstatus) values(%s,%s,%s,%s,%s)"
        val=(s.rno,s.rtype,s.ac,s.price,s.rstatus)
        mycursor.execute(sql,val)
        con.commit()
        mycursor.close()
        con.close()
    def display_rooms(s):
        con=get_conn()
        mycursor=con.cursor()
        mycursor.execute("select * from rooms")
        res=mycursor.fetchall()
        for i in res:
            print(i)
        mycursor.close()
        con.close()
    def room_check(s):
        con=get_conn()
        mycursor=con.cursor()
        mycursor.execute("select * from rooms where rno=%s",(s.rno,))
        res=mycursor.fetchall()
        for i in res:
            print(i)
        mycursor.close()
        con.close()
    def active_rooms(s):
        r=helper("select * from rooms where rstatus= 'active'",fetch=True)
        for i in r:
            print(i)
    def blocked_rooms(s):
        r=helper("select * from rooms where rstatus='blocked'",fetch=True)
        for i in r:
            print(r)
    def update_room(s,nrno=None,nrtype=None,nac=None,nprice=None,nrstatus=None):
        up=[]
        val=[]
        if nrno is not None:
            up.append("rno=%s")
            val.append(nrno)
        if nrtype is not None:
            up.append("rtype=%s")
            val.append(nrtype)
        if nac is not None:
            up.append("ac=%s")
            val.append(nac)
        if nprice is not None:
            up.append("price=%s")
            val.append(nprice)
        if nrstatus is not None:
            up.append("rstatus=%s")
            val.append(nrstatus)
        if up:
            sql=f"update rooms set {','.join(up)} where rid= %s"
            val.append(s.rid)
            helper(sql,val)
            print("updated")
        else:
            print("no field to update")
    def delete_room(s):
        helper("delete from rooms where rid=%s",(s.rid,))

