from datetime import datetime,date,time,timedelta
import time as t
from logging import currentframe
#
#
#
# now = datetime.now()
# print("Hozir",now)
# #
# #
# today=date.today()
# print("Bugun",today)
#
#
# current_time =now.time()
# print("Vaqt",current_time)
# #
# #
# d=date(2025,8,10)
# print("Maxsus sana",d)
# import calendar as c
# Oktyabr=c.calendar(2025)
# print(Oktyabr)
# #
# son=int(input("Son: "))
#
# print(f"{son:_}".replace("_"," "))
#
# tm=time(14,30,45)
# print("maxsus vaqt", tm)
#
# yarim_kun=timedelta(hours=12)
# print("12 soatdan keyin",now+yarim_kun)
#
# print("formatlangan:",now.strftime("%Y-%m-%d%H:"))

# 10TA AMALIY KODLAR
# from datetime import datetime,date,time,timedelta
import time as t

#1 hzoirgi sana
# print(date.today())

#2 maxsus sana
# print(date(2000,1,1))

#3 joiriy vaqt
# print(datetime.now()+timedelta(days=7))

#4 7 kun qoshish
# print(datetime.now()+timedelta(days=7))

# 5 1 oy oldingi sana  (30 kun farq)
# print(datetime.now()- timedelta(days=30))

# 6 formatlash
print(datetime.now().strftime("%d/%m/%Y"))

# 7 stringdan dateime
print(datetime.strptime("10-08-2025","%d-%m-%Y"))

#8 timestamp olish
# print(t.time())

#9 kutish
# t.sleep(1)
# print("1soniyadan keyin")

#10 faqat soat,minut olish
# now=datetime.now()
# print(now.hour,now.minute)

# mashqlar
#1 hozirgi yilni ekranga chiqarish
# print(date.today())

#2
# today=date.today()
# print("Bugun",today)

#3








#4
print(datetime.now()+timedelta(days=100))