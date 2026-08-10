import time
import datetime

def get_time():
    return time.time()

def get_delta_time(t : float):
    return datetime.timedelta(seconds=t)