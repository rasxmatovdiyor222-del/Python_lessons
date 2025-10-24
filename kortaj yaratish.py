mevalar=("olma","banan","anor")
print(mevalar)

#elementga murojat
print(mevalar[0]) #birinchi element
print(mevalar[-1]) #oxirgi element

#kesish (slise)
print(mevalar[0:2])#('oolma,'banan')

#aralash turdagi tyuple
aralash=(1,"matn",True,3.14)

print(aralash)


#bitta elementli tuple

bir=(42,)
print(bir,type(bir))

#tuple ichida tuple
ichki =(1,(2,3),4)
print(ichki[1][0]) #2

# tuple unpacking
x,y,z=mevalar
print(x,y,z)

print(bir,aralash,ichki)