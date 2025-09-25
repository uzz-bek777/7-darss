def kopaytma(*args):
    natija = 1
    for son in args:
        natija *= son
    return natija
print(kopaytma(2, 3, 4))
#2
def summ(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
summ(ism="Nurmuhammad", yosh=14, kasb="oquvchi")
#3
def xz(*args):
    uzun = []
    for matn in args:
        uzun.append(len(matn))
    return uzun
print(xz("salom", "dunyo", ))  
#4
def aa(*args):
    musbat = []
    for son in args:
        if son > 0:
            musbat.append(son)
    return musbat
print(aa(-1,2,4,3,6,7,-8,9,5,0))
#5
def malumot(*args, **kwargs):
    for qol in args:  
        print("nmadur yoz :" ,qol)

    for kalit, value in kwargs.items(): 
        print(f"{kalit}: {value}")
cc = input("nmadur yoz : ")
ism = input("Ism: ")
familiya = input("Familiya: ")
yosh = int (input("Yosh: "))
malumot(cc,ism=ism, familiya=familiya, yosh=yosh)
    