import pytz
from datetime import datetime, timezone
tz = pytz.timezone('Asia/Bangkok')

"""
How to use this class for formatting Thai current time
------------------------------------------------------

now = datetime.now(tz)
thNow = ThaiDateTime(now)
print(thNow.day())
print(thNow.month())
print(thNow.year())
print(thNow.time())
print(thNow.date())
print(thNow.datetime())
"""

class ThaiDateTime:
  def __init__(self, dt):
    self.dt = dt

  def day(self):
    return self.dt.day

  def month(self):
    return 'x มกราคม กุมภาพันธ์ มีนาคม เมษายน พฤษภาคม มิถุนายน กรกฎาคม สิงหาคม กันยายน ตุลาคม พฤศจิกายน ธันวาคม'.split()[self.dt.month]
  
  def year(self):
    return self.dt.year + 543

  def time(self):
    return self.dt.strftime('%H:%M:%S')

  def date(self):
    return "%d %s %d"%(self.day(), self.month(), self.year()) # 30 ตุลาคม 2560

  def datetime(self):
    return "%d %s %d %s"%(self.day(), self.month(), self.year(), self.time()) # 30 ตุลาคม 2560 20:45:30
