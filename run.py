from kitabxana import *
kitabxana = Kitabxana()
print("Kitabxana Programına Xoş Gəldiniz.\n")
while True:
    print("""***********************************
Əməliyyatlar:

1. Kitabları Göstər

2. Kitab Sorğula

3. Kitab əlavə et

4. Kitab Sil

5. Çap Sayını Artır

Çıxmaq üçün 'q' yə basın.
***********************************""")

    əməliyyat = input("Edəcəyiniz əməliyyat: ")


    if əməliyyat == "q":
        print("Program Sonlandırılır.....")
        time.sleep(0.5)
        kitabxana.elaqe_kes()
        break


    elif əməliyyat == "1":
        print("Kitabxanadakı kitablar sorğulanır...")
        time.sleep(0.5)
        kitabxana.kitablari_goster()


    elif əməliyyat == "2":
        ad = input("Hansı kitabı istəyirsiniz ? ").strip()
        print("Kitab Axtarılır...")
        time.sleep(0.5)
        var = kitabxana.kitab_var_mi(ad)
        if var:
            print("*****Kitab tapıldı******")
            print("************************")
            kitabxana.kitab_sorgula(ad)
            print()
        else:
            print(f"Kitabxanada '{ad}' adlı kitab mövcud deyil.")
            print()

    elif əməliyyat == "3":
        ad = kitabxana.deyer_al("Ad")
        müəllif = kitabxana.deyer_al("Müəllif")
        nəşriyyat = kitabxana.deyer_al("Nəşriyyat")
        janr = kitabxana.deyer_al("Janr")
        while True:
            try:
                çap_sayı = float(input("Çap_sayı:"))
                if not çap_sayı.is_integer() or çap_sayı <= 0:
                    raise ValueError
                çap_sayı = int(çap_sayı)
                break
            except ValueError:
                print("Düzgün bir müsbət tam ədəd daxil edin.")
        print("Kitab yoxlanılır...")
        time.sleep(0.5)
        if kitabxana.kitab_var_mi(ad):
            print(f"XƏTA: '{ad}' adlı kitab artıq kitabxanada mövcuddur.")
            print("Əlavə etmə əməliyyatı ləğv edildi.\n")
        else:

            yeni_kitab = Kitab(ad,müəllif,nəşriyyat,janr,çap_sayı)
            print("Kitab əlavə edilir....")
            time.sleep(0.5)
            kitabxana.kitab_elave_et(yeni_kitab)
            print("Kitab Əlavə edildi.")


    elif əməliyyat == "4":
        ad = input("Hansı kitabı silmək istəyirsiniz?: ").strip()
        print("Kitab axtarılır...")
        
        
        time.sleep(0.5)
        
        if kitabxana.kitab_var_mi(ad):
            print("Kitab tapıldı.")
            cavab = input("Silmək istədiyinizə əminsiniz ? (Y/N): ")
            if cavab.lower() == "y" :
                print(f"{ad} silinir.....")
                time.sleep(0.5)
                kitabxana.kitab_sil(ad)
                print(f"Kitabxanadan '{ad}' adlı kitab silindi.")
            else:
                print("Silinmə əməliyyatı ləğv edildi.")
        else:
            print(f"Kitabxanada '{ad}' adlı kitab mövcud deyil.")    
        

    elif əməliyyat == "5":
        ad = input("Hansı kitabın çap sayını artırmaq istəyirsiniz?: ").strip()
        if not ad:
            print("Kitab adı boş ola bilməz.")
            
        else:
            print("Kitab axtarılır...")
            time.sleep(0.5)
            var = kitabxana.kitab_var_mi(ad)

            if var:
                while True:
                    try:
                        say = float(input("Neçə ədəd artırılsın?: "))
                        if not say.is_integer() or say <= 0:
                            raise ValueError
                        say = int(say)
                        break
                    except ValueError:
                        print("Düzgün bir müsbət tam ədəd daxil edin.")
                print("Çap sayı artırılır...")
                time.sleep(0.5)
                kitabxana.cap_sayi_artir(ad, say)
                print(f"'{ad}' adlı kitabın çap sayı artırıldı.")
            else:
                print(f"Kitabxanada '{ad}' adlı kitab mövcud deyil.")
   
        
    
    else:
        print("Etibarsız Əməliyyat...")
    print("\n" + "="*25)
    input("Ana menyuya qayıtmaq üçün Enter düyməsinə basın...")
    print("\n")
