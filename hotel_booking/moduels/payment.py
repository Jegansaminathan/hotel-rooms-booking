from utility import helper

class payment:
    def __init__(s, pid=None, bid=None, amount=None, pdate=None, pmethod=None, pstatus=None):
        s.pid = pid
        s.bid = bid
        s.amount = amount
        s.pdate = pdate
        s.pmethod = pmethod
        s.pstatus = pstatus
        
    def add_payment(s):
        sql = "INSERT INTO payment (bid, amount, pmethod, pstatus) VALUES (%s, %s, %s, %s)"
        val = (s.bid, s.amount, s.pmethod, s.pstatus)
        helper(sql, val)
        print("Payment record created (status = pending).")

    def confirm_payment(s):
        sql = "UPDATE payment SET pstatus='paid', pdate=NOW() WHERE bid=%s"
        val = (s.bid,)
        helper(sql, val)
        print("Payment confirmed successfully.")

    def refund_payment(s):
        sql = "UPDATE payment SET pstatus='refunded' WHERE bid=%s AND pstatus='paid'"
        val = (s.bid,)
        helper(sql, val)
        print("Payment refunded for booking", s.bid)

    def view_all(s):
        sql = "SELECT * FROM payment"
        res = helper(sql, fetch=True)
        for r in res:
            print(r)

    def view_by_booking(s):
        sql = "SELECT * FROM payment WHERE bid=%s"
        val = (s.bid,)
        res = helper(sql, val, fetch=True)
        for r in res:
            print(r)
    def rem_pay(s):
        sql="UPDATE payment SET amount=(amount+%s),pstatus='paid', pdate=NOW() WHERE bid=%s and pstatus='pending'"
        val=(s.amount,s.bid)
        helper(sql,val)
        print(f"amount{s.amount} is added to bid {s.bid}")
    