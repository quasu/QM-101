import sys

from hesap_makinesi import (
    kuantum_yarim_toplayici,
    kuantum_tam_toplayici,
    kuantum_iki_bit_toplayici,
    kapi_uygula,
    rastgele_sayi_uret,
)
from algoritmalar import (
    bell_durumu,
    deutsch_jozsa,
    grover_arama,
)


def _bit_al(mesaj: str) -> int:
    while True:
        deger = input(mesaj).strip()
        if deger in ("0", "1"):
            return int(deger)
        print("hatali giris, sadece 0 veya 1 yazabilirsin.")


def _tam_sayi_al(mesaj: str, en_az: int, en_cok: int) -> int:
    while True:
        deger = input(mesaj).strip()
        if deger.isdigit() and en_az <= int(deger) <= en_cok:
            return int(deger)
        print(f"hatali giris, {en_az} ile {en_cok} arasinda bir sayi gir.")


def demo_calistir() -> None:
    print("=== qm101 kuantum hesap makinesi ve algoritmalar demosu ===\n")

    print("1) kuantum yarim toplayici (a=1, b=1)")
    yarim = kuantum_yarim_toplayici(1, 1)
    print(f"sonuc -> toplam: {yarim['toplam']}, elde: {yarim['elde']}")
    print(f"olcum sayimlari: {yarim['sayimlar']}")
    print(yarim["devre"])
    print()

    print("2) kuantum tam toplayici (a=1, b=1, elde_giris=1)")
    tam = kuantum_tam_toplayici(1, 1, 1)
    print(f"sonuc -> toplam: {tam['toplam']}, elde_cikis: {tam['elde']}")
    print(f"olcum sayimlari: {tam['sayimlar']}")
    print(tam["devre"])
    print()

    print("3) kuantum 2-bit toplayici (2 + 3)")
    iki_bit = kuantum_iki_bit_toplayici(2, 3)
    print(f"sonuc: {iki_bit['sonuc']} (ikili: {iki_bit['ikili']})")
    print(f"olcum sayimlari: {iki_bit['sayimlar']}")
    print(iki_bit["devre"])
    print()

    print("4) tek kubit kapi simulasyonu (|0> durumuna h kapisi)")
    kapi_sonuc = kapi_uygula("h", baslangic=0)
    print(f"teorik olasiliklar: {kapi_sonuc['olasiliklar']}")
    print(f"olcum sayimlari: {kapi_sonuc['sayimlar']}")
    print(kapi_sonuc["devre"])
    print()

    print("5) kuantum rastgele sayi uretici (4 bit)")
    sayi, bitler, devre = rastgele_sayi_uret(4)
    print(f"uretilen bitler: {bitler} -> onluk sayi: {sayi}")
    print(devre)
    print()

    print("6) bell durumu (dolaniklik)")
    bell = bell_durumu()
    print(f"olcum sayimlari: {bell['sayimlar']}")
    print(bell["devre"])
    print()

    print("7) deutsch-jozsa algoritmasi (dengeli fonksiyon, 3 kubit)")
    dj = deutsch_jozsa("dengeli", n_kubit=3)
    print(f"algoritma karari: {dj['karar']}")
    print(f"olcum sayimlari: {dj['sayimlar']}")
    print(dj["devre"])
    print()

    print("8) grover arama algoritmasi (hedef: 10)")
    gr = grover_arama("10")
    print(f"hedef: {gr['hedef']}, en cok olculen: {gr['bulunan']}")
    print(f"olcum sayimlari: {gr['sayimlar']}")
    print(gr["devre"])


def menu_goster() -> None:
    print("\n--- qm101 kuantum hesap makinesi ve algoritmalar ---")
    print("1. kuantum yarim toplayici (1 bit + 1 bit)")
    print("2. kuantum tam toplayici (1 bit + 1 bit + elde)")
    print("3. kuantum 2-bit toplayici (0..3 + 0..3)")
    print("4. tek kubit kapi simulasyonu (x, h, y, z)")
    print("5. kuantum rastgele sayi uret")
    print("6. bell durumu (dolaniklik)")
    print("7. deutsch-jozsa algoritmasi")
    print("8. grover arama algoritmasi (2 kubit)")
    print("0. cikis")


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo_calistir()
        return

    while True:
        menu_goster()
        secim = input("seciminiz: ").strip()

        if secim == "0":
            print("cikis yapiliyor...")
            break
        elif secim == "1":
            a = _bit_al("a biti (0/1): ")
            b = _bit_al("b biti (0/1): ")
            s = kuantum_yarim_toplayici(a, b)
            print(f"toplam: {s['toplam']}, elde: {s['elde']}")
            print(f"sayimlar: {s['sayimlar']}")
            print(s["devre"])
        elif secim == "2":
            a = _bit_al("a biti (0/1): ")
            b = _bit_al("b biti (0/1): ")
            e = _bit_al("elde giris (0/1): ")
            s = kuantum_tam_toplayici(a, b, e)
            print(f"toplam: {s['toplam']}, elde cikis: {s['elde']}")
            print(f"sayimlar: {s['sayimlar']}")
            print(s["devre"])
        elif secim == "3":
            s1 = _tam_sayi_al("ilk sayi (0-3): ", 0, 3)
            s2 = _tam_sayi_al("ikinci sayi (0-3): ", 0, 3)
            s = kuantum_iki_bit_toplayici(s1, s2)
            print(f"sonuc: {s1} + {s2} = {s['sonuc']} (ikili: {s['ikili']})")
            print(f"sayimlar: {s['sayimlar']}")
            print(s["devre"])
        elif secim == "4":
            kapi = input("kapi sec (x, h, y, z): ").strip().lower()
            baslangic = _bit_al("baslangic kubiti (0/1): ")
            try:
                s = kapi_uygula(kapi, baslangic=baslangic)
                print(f"teorik olasiliklar: {s['olasiliklar']}")
                print(f"sayimlar: {s['sayimlar']}")
                print(s["devre"])
            except ValueError as hata:
                print(f"hata: {hata}")
        elif secim == "5":
            bit_sayisi = _tam_sayi_al("kac bitlik sayi uretilsin (1-16): ", 1, 16)
            sayi, bitler, devre = rastgele_sayi_uret(bit_sayisi)
            print(f"bitler: {bitler} -> sayi: {sayi}")
            print(devre)
        elif secim == "6":
            s = bell_durumu()
            print(f"bell durumu sayimlari: {s['sayimlar']}")
            print(s["devre"])
        elif secim == "7":
            tip = input("fonksiyon tipi (sabit_0, sabit_1, dengeli): ").strip().lower()
            n = _tam_sayi_al("giris kubit sayisi (1-6): ", 1, 6)
            try:
                s = deutsch_jozsa(tip, n_kubit=n)
                print(f"karar: {s['karar']}")
                print(f"sayimlar: {s['sayimlar']}")
                print(s["devre"])
            except ValueError as hata:
                print(f"hata: {hata}")
        elif secim == "8":
            hedef = input("aranacak 2-bit durum (00, 01, 10, 11): ").strip()
            try:
                s = grover_arama(hedef)
                print(f"hedef: {s['hedef']}, bulunan: {s['bulunan']}")
                print(f"sayimlar: {s['sayimlar']}")
                print(s["devre"])
            except ValueError as hata:
                print(f"hata: {hata}")
        else:
            print("gecersiz secim, listeden bir numara gir.")


if __name__ == "__main__":
    main()
