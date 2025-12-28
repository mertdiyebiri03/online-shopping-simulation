import storage
import datetime

def siparis_olustur(sepet, toplam_tutar):
    yeni_siparis = {
        "zaman": str(datetime.datetime.now()),
        "urunler": sepet,
        "toplam": toplam_tutar
    }
    
    # Eski siparişleri oku, yenisini ekle, kaydet
    eski_siparisler = storage.oku("data/orders.json")
    eski_siparisler.append(yeni_siparis)
    storage.kaydet("data/orders.json", eski_siparisler)
    print("Siparişin kaydedildi!")