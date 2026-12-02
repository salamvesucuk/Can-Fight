import random

class Fighter:
    def __init__(self, name, leben):
        self.name = name
        self.leben = leben
        self.yeme_hakki = 3

    def schlag(self, hedef):
        hasar = random.randint(20,25)
        hedef.leben -= hasar
        print(f"{self.name} {hedef.name} nin yüzüne bir tane vurdun")

    def defend_take_damage(self, secim, hedef):
        hasar = random.randint(20,25)

        if secim == 2:
            azaltilmis_hasar = hasar - 19
            hedef.leben - azaltilmis_hasar
            print(f"Tebrikler kendinizi savundunuz, sadece {azaltilmis_hasar} hasar aldiniz.")

        else:
            hedef.leben -= hasar
            if secim == 1:
                print(f"{self.name} dan {hedef.name} a bir sol krose geldi")
            elif secim == 3:
                print(f"{self.name} seni umursamdi ve sana aniden vurdu.(Alinan hasar {hasar})")
            elif secim == 5:
                print(f"{hedef.name} baris teklifini kabul etmedi ve sana vurdu.")
    def benutzen(self):
        if self.yeme_hakki > 0:
            self.leben += 25
            self.yeme_hakki -= 1
        else:
            print("Yeme hakki kalmadi")
    def frieden(self, hedef):
        senaryo1 = random.randint(1,3)
        print(f"Baris teklif ettiniz...")
        if senaryo1 == 2:
            print(f"{hedef.name} baris teklifini kabul etti ve dost oldunuz.")
            return "Baris sonu"

        else:
            gegner.defend_take_damage(secim=5, hedef=spieler)
            return "Devam"
        
spieler = Fighter(name="Oyuncu", leben= 100)
gegner = Fighter(name="Can", leben= 100)

sonuc = ""

while spieler.leben > 0 and gegner.leben > 0:
    print("------- Can Fight -------")
    print("(1) schlag, (2) defend, (3) reden, (4) benutzen, (5) frieden, (6) beenden")
    print(f"Senin canin: {spieler.leben} | Can in cani: {gegner.leben}")

    try:
        secim = int(input("Seciminz: "))
    except ValueError:
        print("Sadece sayi giriniz")

    if secim == 1:
        spieler.schlag(gegner)
        if gegner.leben > 0:
            gegner.defend_take_damage(secim, hedef=spieler)

        else:
            print(f"{gegner.name} sana vuramadan devrildi.")

    elif secim == 2:
        gegner.defend_take_damage(secim=2, hedef=spieler)

    elif secim == 3:
        senaryo = random.randint(1,10)
        if senaryo == 1:
            print(f"{gegner.name} a neden dövüstügünüzü sordun")
            print(f"O sana 'Yemeğimi yerken çaldın ya!' dedi.")
            print("Sonra ona bir döner ısmarladın ve arkadaş oldunuz.")
            sonuc = "Döner sonu"
            break

    elif secim == 4:
        spieler.benutzen()

    elif secim == 5:
        sonuc =spieler.frieden(gegner)
        if sonuc == "Baris sonu":
            break

        else:
            gegner.defend_take_damage(secim=5, hedef=spieler)
            
    elif secim == 6:
        print("Oyundan cikiliyor...")
        break

if sonuc == "Döner sonu":
    print("Gizli son: ARKADASLIK.")

elif sonuc == "Baris sonu":
    print("baristiniz.")

elif gegner.leben <= 0:
    print(f"{gegner.name} i yerle bir ettiniz ve kazandiniz.")
    print("Ancak sizin icin geri dönecek...")

else:
    print(f"{gegner.name} sizi yerle bir etti ve kaybettiniz.")
    print("Ama pes etmeyin, tekrar deneyin.")