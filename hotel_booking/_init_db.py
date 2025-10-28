from utility import helper

def schedule_on():
    helper("set global event_scheduler=ON;")

def set_auto_check():
    event = """
    CREATE EVENT IF NOT EXISTS auto_notused
    ON SCHEDULE EVERY 10 MINUTE
    STARTS CURRENT_TIMESTAMP + INTERVAL 1 MINUTE
    DO
      UPDATE booking
      SET bstatus='notused'
      WHERE bstatus='booked'
      AND DATE(bout) < CURDATE();
    """
    helper(event)
    
if __name__ == "__main__" :
    schedule_on()
    set_auto_check()
    print("auto check enabled")