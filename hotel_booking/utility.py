from db import get_conn

def helper(query,param=None,fetch=False,autoid=False):
    con=get_conn()
    mycursor=con.cursor()
    mycursor.execute(query,param)
    if(fetch):
        res=mycursor.fetchall()
    else :
        res=None

    if autoid:
        recid=mycursor.lastrowid
    else:
        recid=None
    con.commit()
    mycursor.close()
    con.close()

    return recid if autoid else res 
   