import json
import csv
from os import write

# # json
# data={
#     "ism":"Python",
#     "age":32,
#     "skills":["Python","Django","SQL"]
# }
#
# #JSON ga aylantirish (string)
# json_str=json.dumps(data,ensure_ascii=False,indent=4)
# print(json_str)
#
# # JSON faylga yozish
# with open("data.json",'w',encoding="utf-8") as f:
#     json.dump(data,f,ensure_ascii=False,indent=4)
#
#JSON fayldan oqish
# with open("data.json","r",encoding="utf-8") as f:
#     loaded_data=json.load(f)
# print(loaded_data)
#
#
# # --------- CSV----------.
# rows=[
#     ["name","age","city"],
#     ["Hasan","32","Denov"],
#     ["Ali","28","toshkent"]
# ]
#
# #CSV yozish
# with open("people.csv","w",newline="",encoding="utf-8") as f:
#     writer=csv.writer(f)
#     writer.writerows(rows)

#CSV oqish
# with open("people.csv","r",encoding="utf-8") as f:
#     reader = csv.reader(f)
#     for row in reader:
#         print(row)
#

#amaliy kodlar
import _json
import csv
#1 Dict json strring
# print(json.dumps({"a":1,"b":2}))

#2 Json string..
# print(json.loads('{"a":1,"b":2}'))


#3 faylga json yozish
# with open("test.json","w") as f:
#     json.dump({"name":"Ali"},f)

#4 Fayldan Json oqish
# with open("test.json","r") as f:
#     print(json.load(f))

#5 CSV fayl yaratish
# with open("data.csv","w",newline="") as f:
#     w=csv.writer(f)
#     w.writerows([[1,"ali"],[2,"vali"]])

#6 CSV faylga kop qator yozish
# with open("multi.csv","w",newline="") as f:
#     w = csv.writer(f)
#     w.writerow([[1,"ali"],[2,"vali"]])

#7 CSV fayldan oqish
# with open("multi.csv","r") as f:
#     for row in csv.reader(f):
#         print(row)

# 8 JSON formatlash (indent)
# print(json.dumps({"x":1,"y":2},indent=4))

#9 JSON,ni  UTF-8 bilan yozish
# with open("utf.json","w",encoding="utf-8") as f:
#     json.dump({"ism":"O'ktam"},f,ensure_ascii=False)

#10 CSV fayldan malumotlarni lisyga olish
# with open("multi.csv","r") as f:
# #     data=list(csv.reader(f))
# #     print(data)


#MASHQLAR

# 1 lugatni JSON stringga aylantirish
# data={
#     "ism":"Hasan",
#     "yosh":32,
#     "skills":["Python","Django","SQL"]
# }

#2 matnhni python lug'atiga aylantirish
# print(json.dumps({"a":10,"b":20}))

#3 4ta talaba amlumotlarini chiqarish
# with open("test.json","w") as f:
#     json.dump({"name":"Ali"},f)
#     json.dump({"yosh":20},f)
#     json.dump({"kurs":3},f)
#     #2-talaba
#     json.dump({"name": "Jaxongir"}, f)
#     json.dump({"yosh": 17}, f)
#     json.dump({"kurs": 4}, f)
#     #3-talaba
#     json.dump({"name": "Javohir"}, f)
#     json.dump({"yosh": 30}, f)
#     json.dump({"kurs": 1}, f)
#     #4-talaba
#     json.dump({"ism": "Fayizbek"}, f)
#     json.dump({"yosh": 0.3}, f)
#     json.dump({"kurs": 0.5}, f)
#4
# with open("data.json","r") as f:
#     print(json.load(f))

#5
# with open("data.csv","w",newline="") as f:
#     w=csv.writer(f)
#     w.writerow(["id","name"])
#     w.writerow([1,"hasan"])






























