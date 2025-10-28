from utility import helper
from decimal import Decimal

class booking:
    def __init__(s,bid=None,cid=None,rid=None,boin=None,bout=None,dtime=None,bstatus=None):
        s.bid=bid
        s.cid=cid
        s.rid=rid
        s.bin=boin
        s.bout=bout
        s.dtime=dtime
        s.bstatus=bstatus
    def add_booking(s):
        sql="select * from rooms where rid=%s and rid not in (select rid from booking where bstatus in('booked','checkin') AND NOT (bout < %s OR bin > %s)) and rstatus <> 'blocked' "
        val=(s.rid,s.bin,s.bout)
        exist=helper(sql,val,fetch=True)
        if len(exist)==0 :
            print("room is booked check avail rooms")
            return
        if s.dtime != None and s.bstatus !=None:
            sql="insert into booking(cid,rid,bin,bout,dtime,bstatus) values(%s,%s,%s,%s,%s,%s)"
            val=(s.cid,s.rid,s.bin,s.bout,s.dtime,s.bstatus)
        elif s.bstatus != None:
            sql="insert into booking(cid,rid,bin,bout,bstatus) values(%s,%s,%s,%s,%s)"
            val=(s.cid,s.rid,s.bin,s.bout,s.bstatus)
        elif s.dtime != None:
            sql="insert into booking(cid,rid,bin,bout,dtime) values(%s,%s,%s,%s,%s)"
            val=(s.cid,s.rid,s.bin,s.bout,s.dtime)
        else:
            sql="insert into booking(cid,rid,bin,bout) values(%s,%s,%s,%s)"
            val=(s.cid,s.rid,s.bin,s.bout)
        exbid=helper(sql,val,autoid=True)
        sqlpr="select price from rooms where rid=%s"
        val1=(s.rid,)
        price=Decimal(helper(sqlpr,val1,fetch=True)[0][0])
        sqlpay="insert into payment(bid,ramount) values(%s,%s)"
        val=(exbid,price)
        helper(sqlpay,val)
    def cancel_booking(s):
        sql="update booking set bstatus='cancel' where bid=%s"
        helper(sql,(s.bid,))
    def check_out(s):
        sql1="select pstatus from payment where bid=%s"
        r=helper(sql1,(s.bid,),fetch=True)
        if not r:
            print("No payment record found for this booking")
            return
        sta=r[0][0]
        if(sta.lower()=="paid"):
            sql="update booking set bstatus='checkout' where bid=%s"
            helper(sql,(s.bid,))
        else:
            print("payment not completed")
    def check_in(s):
        sql="update booking set bstatus='checkin' where bid=%s"
        helper(sql,(s.bid,))
    def filter_check_in_rooms(s):
        sql="select * from booking where bstatus='checkin'"
        res=helper(sql,fetch=True)
        for i in res:
            print(i)
    def filter_booked_rooms(s):
        sql="select * from booking where bstatus='booked'"
        res=helper(sql,fetch=True)
        for i in res:
            print(i)
    def history_of_booking(s):
        sql="select * from booking;"
        res=helper(sql,fetch=True)
        for i in res:
            print(i)
    def booked_cusomer(s):
        sql="select * from booking where cid=%s"
        val=(s.cid,)
        res=helper(sql,val,fetch=True)
        for i in res:
            print(i)
    def rooms_in_range(s,newstdate,newenddate):
        sql="select * from rooms where rid not in (select rid from booking where bstatus in('booked','checkin') AND NOT (bout < %s OR bin > %s)) and rstatus <> 'blocked'"
        val=(newstdate,newenddate)
        res=helper(sql,val,fetch=True)
        for i in res:
            print(i)
