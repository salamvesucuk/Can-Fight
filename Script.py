import random

p_leben = 100
f_leben = 100
yeme_hakki = 3

def fight():
    global f_leben
    hasar = random.randint(20,25)
    f_leben -= hasar
    print(f"Du hast Adrians Gesicht ein pfaust gegeben.Aber er hat noch {f_leben} leben")

def cans_fight(secim):
    global p_leben
    hasar = random.randint(20,25)
    
    if f_leben <= 0:
        print("Adrian der fettsack könnte nicht mal schlagen.")
    
    elif secim == 2:
        azaltilmis_hasar = hasar - 19
        p_leben -= azaltilmis_hasar
        print(f"Glückwunsch du hast dich verteidigt. Du hast noch {p_leben} leben ")

    else:  
        p_leben -= hasar
          

def reden():
    global p_leben, f_leben
    senaryo = random.randint(1,10)
    if senaryo == 1:
        
        print("Du hast gefragt, warum ihr kämpft...")
        print("Er hat gesagt. Du hast mein essen geklaut du äyri.")
        print("Danach hast ihm ein döner gekauft und seid ihr befreundet.")
        print("GEHEIM ERFOLG: FREUNDSCHAFT")
        
        p_leben = 0
        f_leben = 0
        
    else:
        print("Du hast gefragt, warum ihr kämpft...")
        cans_fight(secim=3)
        print(f"Adrian hat dich ignoriert und hat dich geschlagen. Dein leben ist jetzt {p_leben}")
        

def benutzen():
    global p_leben, yeme_hakki
    
    if yeme_hakki > 0:
        p_leben += 25
        yeme_hakki -= 1
        print(f"Du hast ein apfel gegessen und dein leben ist dafür 25 vermehrt. du hast noch {yeme_hakki} essen möglichkeit")
        print("Adrian hat dich angeguckt wie ,dass er das auch essen will")
    else:
        print("Kein apfel mehr.")

def frieden():
    global p_leben, f_leben
    print("Du hast gefragt, ob ihr frieden machen können...")
    senaryo1 = random.randint(1,2)
    
    if senaryo1 == 1:
        print("Adrian hat es eingenommen und seid ihr befreundet.")
        p_leben = -1
        f_leben = -1
    else:
        cans_fight(secim=5)
        print(f"Adrian hat es abgelehnt und dich geschlagen. Du hast noch {p_leben} leben")



while p_leben > 0 and f_leben > 0:
    hasar = random.randint(20,25)
    
    
    print("------Can Fight------")
    print("(1) SCHLAG, (2) VERTEIDIGUNG ,(3) REDEN ,(4) BENUTZEN ,(5) FRIEDEN")
    print(f"Dein leben {p_leben} | Adrians leben {f_leben}")
    secim = int(input("Was willst du tun?: "))


    if secim == 1:
        fight()
        if f_leben >= 0: 
            cans_fight(secim)
            print(f"Es kam ein pfaust von Adrian zu dir. Du hast noch {p_leben} leben") 
        
    elif secim == 2:
        cans_fight(secim)
    
    elif secim == 3:
        reden()

    elif secim == 4:
        benutzen()

    elif secim == 5:
       frieden()

    else:
        print("Gib ein schlaues antwort")
        continue

    print("-" * 100)

if p_leben == 0 and f_leben == 0:
    print("Döner End")

elif p_leben == -1 and f_leben == -1:
    print("2 seiten haben frieden akzeptiert")  
elif f_leben <= 0:
    print("GEWONNEN!!!! DU HAST ADRIAN BESIEGT.")
    print("aber wird er für dich zurück kommen...")
    

else:
    print("verloren. Adrian hat dich besiegt.")
