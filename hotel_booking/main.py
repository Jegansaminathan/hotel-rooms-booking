from moduels.customer import customer
from moduels.rooms import rooms
from moduels.booking import booking
from moduels.payment import payment
from decimal import Decimal
from _init_db import schedule_on

schedule_on()
while True:
    a=int(input("1.customer\n2.rooms\n3.booking\n4.payment"))
    if(a==1):
        cust=int(input("1.add_customer\n2.display_customer\n3.update\n4.delete\n"))
        if(cust==1):
            cid=int(input("customer_id:"))
            cname=input("\ncustomer_name:")
            phno=input("\ncustomer_phno:")
            address=input("\ncustomer_address:")
            c=customer(cid,cname,phno,address)
            c.add_cust()
        elif(cust==2):
            c=customer
            c.display()
        elif(cust==3):
            uc=int(input("1.update_name\n2.update_phno\n3.update_address"))
            if(uc==1):
                cid=int(input("cid"))
                cname=input("update_name")
                c=customer(cid)
                c.update_name(cname)
            elif(uc==2):
                cid=int(input("cid"))
                cphno=input("update_phno")
                c=customer(cid)
                c.update_phno(cphno)
            elif(uc==3):
                cid=int(input("cid"))
                caddress=input("update_address")
                c=customer(cid)
                c.update_address(caddress)
            else:
                continue
        elif(cust==4):
            cid=int(input("cid"))
            c=customer(cid)
            c.delete()
        else:
            break
    elif(a==2):
        ro=int(input("1.add_rooms\n2.show_rooms\n3.room_check\n4.active_rooms\n5.update_room\n6.delete_room\n7.blocked_rooms"))
        if(ro==1):
            rno=int(input("rno"))
            rtype=int(input("rtype"))
            ac=input("ac")
            price=int(input("price"))
            rstatus=input("status")
            r=rooms(rno=rno,rtype=rtype,ac=ac,price=price,rstatus=rstatus)
            r.add_rooms()
        elif(ro==2):
            r=rooms()
            r.display_rooms()
        elif(ro==3):
            rno=int(input("rno"))
            r=rooms(rno)
            r.room_check()
        elif(ro==4):
            r=rooms()
            r.active_rooms()
        elif(ro==5):
            rid=input("rid")
            rno=input("rno")
            rtype=input("rtype")
            ac=input("ac")
            price=input("price")
            rstatus=input("status")
            r=rooms(rid)
            rno=int(rno) if rno.strip() !="" else None 
            rtype=int(rtype) if rtype.strip() !="" else None
            price=int(price) if price.strip() !="" else None
            r.update_room(nrno=rno,nrtype=rtype,nac=ac or None,nprice=price,nrstatus=rstatus or None)
        elif(ro==6):
            rid=int(input("rid"))
            r=rooms(rid)
            r.delete_room()
        elif(ro==7):
            r=rooms()
            r.blocked_rooms()
        else:
            break
    elif(a==3):
        ro=int(input("1.add_booking\n2.avail_room_date_range\n3.cancel_booking\n4.checkin\n5.checkout\n6.allcheckin\n7.booked_rooms\n8.history\n9.customer booking"))
        if(ro==1):
            # bid=int(input("bid"))
            cid=int(input("cid"))
            rid=int(input("rid"))
            boin=input("bin_date")
            bout=input("bout_date")
            dtime=input("time")
            bstatus=input("status(booked,checkin)")
            c=booking(cid=cid,rid=rid,boin=boin,bout=bout,dtime=dtime or None,bstatus=bstatus or None)
            c.add_booking()
        elif(ro==2):
            indate=input("indate yyyy/mm/dd")
            outdate=input("outdate yyyy/mm/dd")
            c=booking()
            c.rooms_in_range(indate,outdate)
        elif(ro==3):
            bid=int(input("bid"))
            c=booking(bid)
            c.cancel_booking()
        elif(ro==4):
            bid=int(input("bid"))
            c=booking(bid)
            c.check_in()
        elif(ro==5):
            bid=int(input("bid"))
            c=booking(bid)
            c.check_out()
        elif(ro==6):
            c=booking()
            c.filter_check_in_rooms()
        elif(ro==7):
            c=booking()
            c.filter_booked_rooms()
        elif(ro==8):
            c=booking()
            c.history_of_booking()
        elif(ro==9):
            cid=int(input("cid"))
            c=booking(cid=cid)
            c.booked_cusomer()
        else:
            break
    elif(a==4):
        p=int(input("1.add_payment\n2.confirm_pay\n3.refund_pay\n4.view_all\n5.view_by_bid\n6.remaining_pay"))
        if(p==1):
            bid=int(input("bid"))
            amount=Decimal((input("amount")))
            pmethod=input("pmethod")
            pstatus=input("pstatus")
            if pmethod =='':
                cpmethod ="cash"
            else:
                cpmethod=pmethod
            if pstatus == '':
                cpstatus = "pending"
            else:
                cpstatus=pstatus
            pay=payment(bid=bid,amount=amount,pmethod=cpmethod,pstatus=cpstatus)
            pay.add_payment()
        elif(p==2):
            bid=int(input("bid"))
            ammountpay=Decimal((input("amount")))
            pay=payment(bid=bid)
            pay.confirm_payment()
        elif(p==3):
            bid=int(input("bid"))
            pay=payment(bid=bid)
            pay.refund_payment()
        elif(p==4):
            pay=payment()
            pay.view_all()
        elif(p==5):
            bid=int(input("bid"))
            pay=payment(bid=bid)
            pay.view_by_booking()
        elif(p==6):
            bid=int(input("bid"))
            amou=int(input("amount"))
            pay=payment(bid=bid,amount=amou)
            pay.rem_pay()
    else:
        break