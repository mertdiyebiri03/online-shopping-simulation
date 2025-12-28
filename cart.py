def sepete_ekle(sepet, urun, adet):
    # Sepete basitçe sözlük olarak ekle
    sepet.append({
        "id": urun["id"],
        "name": urun["name"],
        "price": urun["price"],
        "adet": adet
    })
    print(f"{adet} adet {urun['name']} sepete atıldı!")

def sepeti_goster(sepet):
    toplam = 0
    print("\n--- SEPETİN ---")
    for urun in sepet:
        tutar = urun['price'] * urun['adet']
        toplam += tutar
        print(f"{urun['name']} x {urun['adet']} = {tutar} TL")
    return toplam