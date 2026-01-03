ad = input("Kullanıcı adı giriniz: ").strip()

if ad == "":
    print("Geçersiz: Kullanıcı adı boş olamaz.")

elif len(ad) < 5:
    print("Geçersiz: En az 5 karakter olmalı.")

elif ad[0].isdigit():
    print("Geçersiz: Rakam ile başlayamaz.")

elif " " in ad:
    print("Geçersiz: Boşluk içermez.")

else:
    gecerli = True

    for karakter in ad:
        if not (karakter.isalnum() or karakter == "-"):
            gecerli = False
            break

    if gecerli :
        print("Geçerli kullanıcı adı")
    else:
        print("Geçersiz: Sadece harf, rakam ve _kullanılabilir")
