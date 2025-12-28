import storage
import catalog
import cart
import orders

# Dosyaların yerleri
URUN_DOSYASI = "data/products.json"

# Program başlarken ürün yoksa bunları oluştur (Otomatik)
baslangic_urunleri = [
    {"id": "1", "name": "Muz", "category": "Yiyecek", "price": 10, "stock": 100},
    {"id": "2", "name": "Bilgisayar", "category": "Teknoloji", "price": 20000, "stock": 5},
    {"id": "3", "name": "Kulaklik", "category": "Teknoloji", "price": 500, "stock": 20}
]

def main():
    # Ürünleri yükle
    urunler = storage.oku(URUN_DOSYASI)
    if not urunler: # Eğer dosya boşsa başlangıç ürünlerini kaydet
        urunler = baslangic_urunleri
        storage.kaydet(URUN_DOSYASI, urunler)

    sepetim = []

    while True:
        print("\n1. Ürünleri Gör")
        print("2. Sepete Ekle")
        print("3. Ödeme Yap")
        print("4. Çıkış")
        
        secim = input("Seçimin: ")

        if secim == "1":
            catalog.urunleri_goster(urunler)

        elif secim == "2":
            id = input("Hangi ürün ID'si?: ")
            adet = int(input("Kaç tane?: "))
            
            bulunan_urun = catalog.urun_bul(urunler, id)
            if bulunan_urun:
                cart.sepete_ekle(sepetim, bulunan_urun, adet)
            else:
                print("Böyle bir ürün yok.")

        elif secim == "3":
            toplam = cart.sepeti_goster(sepetim)
            print(f"Ödemen Gereken: {toplam} TL")
            onay = input("Satın alıyor musun? (e/h): ")
            if onay == "e":
                orders.siparis_olustur(sepetim, toplam)
                sepetim = [] # Sepeti boşalt

        elif secim == "4":
            print("Bay bay!")
            break

if __name__ == "__main__":
    main()