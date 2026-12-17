import time
dogru_kullanici = "admin"
dogru_sifre = "subu_123"
odeme_suresi = 60  
urunler = ["Ekmek", "Süt (1L)", "Yumurta (15'li)", "Beyaz Peynir", "Makarna", "Çay (500g)"]
fiyatlar = [15, 45, 95, 180, 35, 210]
sepet_adetleri = [0, 0, 0, 0, 0, 0]
print("==========================================")
print("  ALIŞVERİŞ SEPETİ SİMÜLASYONUNA HOŞ GELDİNİZ")
print("==========================================")
while True:
    kullanici_adi = input("Kullanıcı Adınız: ").strip()
    sifre = input("Şifreniz: ").strip()
    if kullanici_adi != dogru_kullanici or sifre != dogru_sifre:
        print("Hatalı kullanıcı adı veya şifre! Lütfen tekrar deneyiniz.\n")
        continue
    print(f"\nGiriş başarılı! Hoş geldiniz, {kullanici_adi}.")
    break
while True:
    toplam_urun_adedi = sum(sepet_adetleri)
    print("\n==========================================")
    print(f"      ANA MENÜ (Sepetteki Ürün: {toplam_urun_adedi} adet)")
    print("==========================================")
    print("1 - Ürünleri Listele ve Sepete Ürün Ekle")
    print("2 - Sepetten Ürün Çıkar")
    print("3 - Sepeti Görüntüle")
    print("4 - Alışverişi Tamamla ve Ödeme Yap")
    print("5 - Çıkış Yap")
    secim_girisi = input("Yapmak istediğiniz işlemi seçiniz (1-5): ").strip()
    if not secim_girisi.isdigit():
        print("Hatalı giriş! Lütfen 1 ile 5 arasında bir rakam giriniz.")
        continue
    secim = int(secim_girisi)
    if secim == 1:
        print("\n--- ÜRÜN LİSTESİ ---")
        for i in range(len(urunler)):
            print(f"{i + 1}. {urunler[i]:<18} - {fiyatlar[i]:>4} TL  (Sepette: {sepet_adetleri[i]} adet)")
        urun_no_girisi = input("\nSepete eklemek istediğiniz ürün numarası (İptal için 0): ").strip()
        if not urun_no_girisi.isdigit():
            print("Hatalı giriş! Geçerli bir sayı girmelisiniz.")
            continue
        urun_no = int(urun_no_girisi)
        if urun_no == 0:
            continue
        elif urun_no < 1 or urun_no > len(urunler):
            print("Geçersiz ürün numarası!")
            continue
        adet_girisi = input(f"{urunler[urun_no - 1]} ürününden kaç adet eklemek istersiniz?: ").strip()
        if not adet_girisi.isdigit():
            print("Hatalı giriş! Adet bilgisi pozitif bir tam sayı olmalıdır.")
            continue
        adet = int(adet_girisi)
        if adet <= 0:
            print("Eklenecek adet 0'dan büyük olmalıdır!")
            continue
        sepet_adetleri[urun_no - 1] += adet
        print(f"{adet} adet {urunler[urun_no - 1]} sepete eklendi.")
        print(f"Sepetteki toplam ürün adedi: {sum(sepet_adetleri)}")
    elif secim == 2:
        if sum(sepet_adetleri) == 0:
            print("\nSepetinizde çıkarılacak ürün bulunmamaktadır.")
            continue
        print("\n--- SEPETİNİZDEKİ ÜRÜNLER ---")
        for i in range(len(urunler)):
            if sepet_adetleri[i] > 0:
                ara_toplam = sepet_adetleri[i] * fiyatlar[i]
                print(f"{i + 1}. {urunler[i]:<18} - {sepet_adetleri[i]} adet - {ara_toplam} TL")
        urun_no_girisi = input("\nSepetten çıkarmak istediğiniz ürün numarası (İptal için 0): ").strip()
        if not urun_no_girisi.isdigit():
            print("Hatalı giriş! Geçerli bir sayı girmelisiniz.")
            continue
        urun_no = int(urun_no_girisi)
        if urun_no == 0:
            continue
        elif urun_no < 1 or urun_no > len(urunler):
            print("Geçersiz ürün numarası!")
            continue
        if sepet_adetleri[urun_no - 1] == 0:
            print("Bu ürün sepetinizde bulunmamaktadır!")
            continue
        adet_girisi = input(f"{urunler[urun_no - 1]} ürününden kaç adet çıkarmak istersiniz?: ").strip()
        if not adet_girisi.isdigit():
            print("Hatalı giriş! Adet bilgisi pozitif bir tam sayı olmalıdır.")
            continue
        adet = int(adet_girisi)
        if adet <= 0:
            print("Çıkarılacak adet 0'dan büyük olmalıdır!")
            continue
        elif adet > sepet_adetleri[urun_no - 1]:
            print(f"Sepetinizde sadece {sepet_adetleri[urun_no - 1]} adet {urunler[urun_no - 1]} bulunmaktadır!")
            continue
        sepet_adetleri[urun_no - 1] -= adet
        print(f"{adet} adet {urunler[urun_no - 1]} sepetten çıkarıldı.")
        print(f"Sepetteki toplam ürün adedi: {sum(sepet_adetleri)}")
    elif secim == 3:
        print("\n--- SEPET ÖZETİ ---")
        if sum(sepet_adetleri) == 0:
            print("Sepetiniz şu anda boş.")
        else:
            toplam_tutar = 0
            for i in range(len(urunler)):
                if sepet_adetleri[i] > 0:
                    ara_toplam = sepet_adetleri[i] * fiyatlar[i]
                    toplam_tutar += ara_toplam
                    print(f"- {urunler[i]:<18} | Birim: {fiyatlar[i]:>3} TL | Adet: {sepet_adetleri[i]:>2} | Ara Toplam: {ara_toplam:>4} TL")
            print("----------------------------------------------------------")
            print(f"Toplam Ürün Adedi : {sum(sepet_adetleri)} adet")
            print(f"Genel Toplam Tutar: {toplam_tutar} TL")
    elif secim == 4:
        if sum(sepet_adetleri) == 0:
            print("\nSepetiniz boş! Ödeme yapabilmek için önce sepete ürün eklemelisiniz.")
            continue
        toplam_tutar = 0
        for i in range(len(urunler)):
            toplam_tutar += sepet_adetleri[i] * fiyatlar[i]
        print("\n================ ÖDEME EKRANI ================")
        print(f"Sepetteki Ürün Adedi: {sum(sepet_adetleri)} adet")
        print(f"Ödenecek Toplam Tutar: {toplam_tutar} TL")
        print(f"UYARI: Kredi kartı bilgilerinizi {odeme_suresi} saniye içinde doldurmalısınız!")
        print("==============================================")
        baslangic_zamani = time.time()
        zaman_asimi = False
        while True:
            gecen_sure = time.time() - baslangic_zamani
            if gecen_sure > odeme_suresi:
                zaman_asimi = True
                break
            kalan_sure = int(odeme_suresi - gecen_sure)
            kart_no = input(f"16 Haneli Kredi Kartı Numarası (Kalan süre: {kalan_sure} sn): ").strip()
            if time.time() - baslangic_zamani > odeme_suresi:
                zaman_asimi = True
                break
            if len(kart_no) != 16 or not kart_no.isdigit():
                print("UYARI: Kredi kartı numarası 16 haneli olmalı ve sadece rakamlardan oluşmalıdır!")
                continue
            break
        if zaman_asimi:
            print(f"\nZAMAN AŞIMI UYARISI: {odeme_suresi} saniye içinde ödeme bilgilerini doldurmadınız!")
            print("Alışveriş sepetine yönlendiriliyorsunuz...")
            continue
        # Kart sahibi adı (süre kontrolü ile)
        gecen_sure = time.time() - baslangic_zamani
        if gecen_sure > odeme_suresi:
            print(f"\nZAMAN AŞIMI UYARISI: {odeme_suresi} saniye içinde ödeme bilgilerini doldurmadınız!")
            print("Alışveriş sepetine yönlendiriliyorsunuz...")
            continue
        kalan_sure = int(odeme_suresi - gecen_sure)
        kart_sahibi = input(f"Kart Üzerindeki Ad Soyad (Kalan süre: {kalan_sure} sn): ").strip()
        if time.time() - baslangic_zamani > odeme_suresi:
            print(f"\nZAMAN AŞIMI UYARISI: {odeme_suresi} saniye içinde ödeme bilgilerini doldurmadınız!")
            print("Alışveriş sepetine yönlendiriliyorsunuz...")
            continue
        gecen_sure = time.time() - baslangic_zamani
        if gecen_sure > odeme_suresi:
            print(f"\nZAMAN AŞIMI UYARISI: {odeme_suresi} saniye içinde ödeme bilgilerini doldurmadınız!")
            print("Alışveriş sepetine yönlendiriliyorsunuz...")
            continue
        kalan_sure = int(odeme_suresi - gecen_sure)
        skt = input(f"Son Kullanma Tarihi AA/YY (Kalan süre: {kalan_sure} sn): ").strip()
        if time.time() - baslangic_zamani > odeme_suresi:
            print(f"\nZAMAN AŞIMI UYARISI: {odeme_suresi} saniye içinde ödeme bilgilerini doldurmadınız!")
            print("Alışveriş sepetine yönlendiriliyorsunuz...")
            continue
        while True:
            gecen_sure = time.time() - baslangic_zamani
            if gecen_sure > odeme_suresi:
                zaman_asimi = True
                break
            kalan_sure = int(odeme_suresi - gecen_sure)
            cvv = input(f"3 Haneli CVV Güvenlik Kodu (Kalan süre: {kalan_sure} sn): ").strip()
            if time.time() - baslangic_zamani > odeme_suresi:
                zaman_asimi = True
                break
            if len(cvv) != 3 or not cvv.isdigit():
                print("UYARI: CVV kodu 3 haneli olmalı ve sadece rakamlardan oluşmalıdır!")
                continue
            break
        if zaman_asimi:
            print(f"\nZAMAN AŞIMI UYARISI: {odeme_suresi} saniye içinde ödeme bilgilerini doldurmadınız!")
            print("Alışveriş sepetine yönlendiriliyorsunuz...")
            continue
        print("\n----------------------------------------------")
        print("ÖDEME BAŞARIYLA TAMAMLANDI!")
        print(f"Sayın {kart_sahibi}, {toplam_tutar} TL tutarındaki siparişiniz alınmıştır.")
        print("----------------------------------------------")
        for i in range(len(sepet_adetleri)):
            sepet_adetleri[i] = 0
    elif secim == 5:
        print("\nSistemden çıkış yapılıyor. İyi günler dileriz!")
        break
    else:
        print("Hatalı seçim! Lütfen 1 ile 5 arasında bir değer giriniz.")
