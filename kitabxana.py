import sqlite3
import time 

class Kitab():

    def __init__(self,ad,muellif,nesriyyat,janr,cap_sayi):

        self.ad = ad
        self.muellif = muellif
        self.nesriyyat = nesriyyat
        self.janr = janr
        self.cap_sayi = cap_sayi

    def __str__(self):
        
        return f"Kitab adı: {self.ad}\nMüəllif: {self.muellif}\nNəşriyyat evi: {self.nesriyyat}\nJanr: {self.janr}\nÇap sayı:{self.cap_sayi}"

class Kitabxana():
    
    def __init__(self):
        
        self.elaqe_qur()
    
    def elaqe_qur(self):
        
        self.elaqe = sqlite3.connect("Kitabxana.db")

        self.cursor = self.elaqe.cursor()

        sorgu = "Create Table If not exists kitablar (ad TEXT,muellif TEXT,nesriyyat TEXT,janr TEXT,cap_sayi INT)"

        self.cursor.execute(sorgu)

        self.elaqe.commit()
    
    def elaqe_kes(self):
        if self.elaqe:
            self.elaqe.close()
    
    def kitab_var_mi(self, ad):
        self.cursor.execute("SELECT 1 FROM kitablar WHERE lower(ad) = lower(?)", (ad,))
        return self.cursor.fetchone() is not None
    
    def kitablari_goster(self):
        
        self.cursor.execute("Select * From kitablar")
        
        kitablar = self.cursor.fetchall()

        if len(kitablar) == 0:
            print("Kitabxanada kitab yoxdur...")
        else:
           for i in kitablar:
                print("\n")
                kitab = Kitab(i[0],i[1],i[2],i[3],i[4])
                print(kitab)

    def kitab_sorgula(self,ad):
        
        self.cursor.execute("Select * From kitablar where lower(ad) = lower(?)" , (ad,))
            
        kitablar = self.cursor.fetchall()

        kitab = Kitab(kitablar[0][0],kitablar[0][1],kitablar[0][2],kitablar[0][3],kitablar[0][4])
        print(kitab)

    def kitab_elave_et(self,kitab):
        
        self.cursor.execute("Insert into kitablar Values(?,?,?,?,?)",(kitab.ad,kitab.muellif,kitab.nesriyyat,kitab.janr,kitab.cap_sayi))
        
        self.elaqe.commit()

    def kitab_sil(self,ad):
        self.cursor.execute("Delete From kitablar where lower(ad) = lower(?)",(ad,))
        self.elaqe.commit()

    def cap_sayi_artir(self,ad,say):
        self.cursor.execute("Select * From kitablar where lower(ad) = lower(?)",(ad,))
        kitablar = self.cursor.fetchall()

        cap_sayi = kitablar[0][4]

        cap_sayi = say + int(cap_sayi)

        self.cursor.execute("Update kitablar set cap_sayi = ? where lower(ad) = lower(?)",(cap_sayi,ad))
        
        self.elaqe.commit()
    def deyer_al(self,sahe_adi):
        while True:
            deyer = input(f"{sahe_adi}: ").strip()
            if not deyer:
                print(f"XƏTA '{sahe_adi}' boş ola bilməz. Yenidən daxil edin.")
                continue
            return deyer
