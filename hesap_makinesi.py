from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister
from qiskit.primitives import StatevectorSampler
from qiskit.quantum_info import Statevector


def _ornekleyici_calistir(devre: QuantumCircuit, tekrar: int = 1024, kayit_adi: str = "c") -> dict:
    # qiskit 2.x ile artik execute yok, StatevectorSampler kullaniyoruz
    ornekleyici = StatevectorSampler()
    is_parcacigi = ornekleyici.run([devre], shots=tekrar)
    sonuc = is_parcacigi.result()[0]
    veri = getattr(sonuc.data, kayit_adi)
    return veri.get_counts()


def kuantum_yarim_toplayici(a: int, b: int, tekrar: int = 1024) -> dict:
    if a not in (0, 1) or b not in (0, 1):
        raise ValueError("a ve b sadece 0 veya 1 olabilir")

    # q0=a, q1=b, q2=toplam, q3=elde
    q = QuantumRegister(4, "q")
    c = ClassicalRegister(2, "c")
    qc = QuantumCircuit(q, c)

    # girisleri hazirla, 1 ise x kapisi ile |1> yapiyoruz
    if a == 1:
        qc.x(q[0])
    if b == 1:
        qc.x(q[1])

    qc.barrier()

    # toplam biti icin xor mantigi: iki cnot yeterli
    qc.cx(q[0], q[2])
    qc.cx(q[1], q[2])

    # elde biti sadece ikisi de 1 olunca 1 olur yani toffoli (ccx)
    qc.ccx(q[0], q[1], q[3])

    qc.barrier()

    # c[0] = toplam, c[1] = elde olacak sekilde olcuyoruz
    qc.measure(q[2], c[0])
    qc.measure(q[3], c[1])

    sayimlar = _ornekleyici_calistir(qc, tekrar=tekrar, kayit_adi="c")
    en_cok = max(sayimlar, key=sayimlar.get)

    # dikkat: qiskit bit stringini tersten yaziyor, en sagdaki c[0] yani toplam
    elde = int(en_cok[0])
    toplam = int(en_cok[1])

    return {
        "toplam": toplam,
        "elde": elde,
        "sayimlar": sayimlar,
        "devre": str(qc.draw(output="text")),
    }


def kuantum_tam_toplayici(a: int, b: int, elde_giris: int, tekrar: int = 1024) -> dict:
    if a not in (0, 1) or b not in (0, 1) or elde_giris not in (0, 1):
        raise ValueError("giris bitleri sadece 0 veya 1 olabilir")

    # q0=a, q1=b, q2=elde_giris, q3=toplam, q4=elde_cikis
    q = QuantumRegister(5, "q")
    c = ClassicalRegister(2, "c")
    qc = QuantumCircuit(q, c)

    if a == 1:
        qc.x(q[0])
    if b == 1:
        qc.x(q[1])
    if elde_giris == 1:
        qc.x(q[2])

    qc.barrier()

    # toplam = a xor b xor elde_giris
    qc.cx(q[0], q[3])
    qc.cx(q[1], q[3])
    qc.cx(q[2], q[3])

    # elde_cikis = (a and b) or (a and elde_giris) or (b and elde_giris)
    # burda uc giristen en az ikisi 1 ise q4'e yaziyoruz, ayni anda ucu de 1 olursa
    # 3 tane ccx yine tek sayida flip yapacagi icin sonuc yine 1 cikiyo (cok akillica)
    qc.ccx(q[0], q[1], q[4])
    qc.ccx(q[0], q[2], q[4])
    qc.ccx(q[1], q[2], q[4])

    qc.barrier()

    # c[0]=toplam, c[1]=elde_cikis
    qc.measure(q[3], c[0])
    qc.measure(q[4], c[1])

    sayimlar = _ornekleyici_calistir(qc, tekrar=tekrar, kayit_adi="c")
    en_cok = max(sayimlar, key=sayimlar.get)

    elde = int(en_cok[0])
    toplam = int(en_cok[1])

    return {
        "toplam": toplam,
        "elde": elde,
        "sayimlar": sayimlar,
        "devre": str(qc.draw(output="text")),
    }


def kuantum_iki_bit_toplayici(sayi1: int, sayi2: int, tekrar: int = 1024) -> dict:
    if not (0 <= sayi1 <= 3) or not (0 <= sayi2 <= 3):
        raise ValueError("sayilar 0 ile 3 arasinda olmali (2 bit)")

    # iki tane 2 bitlik sayiyi toplamak icin ripple-carry mantigi kurdum:
    # q0, q1: sayi1 bitleri (q0 en dusuk bit)
    # q2, q3: sayi2 bitleri (q2 en dusuk bit)
    # q4: 0. basamak toplami (s0)
    # q5: 0. basamaktan gelen elde (c1)
    # q6: 1. basamak toplami (s1)
    # q7: en soldaki elde biti (s2)
    q = QuantumRegister(8, "q")
    c = ClassicalRegister(3, "c")
    qc = QuantumCircuit(q, c)

    # bitleri ayirip devreyi |0> veya |1> olarak baslatiyoruz
    if sayi1 & 1:
        qc.x(q[0])
    if (sayi1 >> 1) & 1:
        qc.x(q[1])
    if sayi2 & 1:
        qc.x(q[2])
    if (sayi2 >> 1) & 1:
        qc.x(q[3])

    qc.barrier()

    # ilk basamak icin yarim toplayici (q0 + q2 -> toplam q4, elde q5)
    qc.cx(q[0], q[4])
    qc.cx(q[2], q[4])
    qc.ccx(q[0], q[2], q[5])

    # ikinci basamak icin tam toplayici (q1 + q3 + q5 -> toplam q6, elde q7)
    qc.cx(q[1], q[6])
    qc.cx(q[3], q[6])
    qc.cx(q[5], q[6])

    qc.ccx(q[1], q[3], q[7])
    qc.ccx(q[1], q[5], q[7])
    qc.ccx(q[3], q[5], q[7])

    qc.barrier()

    # c[0]=s0, c[1]=s1, c[2]=s2 -> qiskit cikisinda 's2s1s0' diye okunuyor yani direkt int(ikili, 2)
    qc.measure(q[4], c[0])
    qc.measure(q[6], c[1])
    qc.measure(q[7], c[2])

    sayimlar = _ornekleyici_calistir(qc, tekrar=tekrar, kayit_adi="c")
    en_cok = max(sayimlar, key=sayimlar.get)
    sonuc = int(en_cok, 2)

    return {
        "sonuc": sonuc,
        "ikili": en_cok,
        "sayimlar": sayimlar,
        "devre": str(qc.draw(output="text")),
    }


def kapi_uygula(kapi: str, baslangic: int = 0, tekrar: int = 1024) -> dict:
    kapi_kucuk = kapi.strip().lower()
    if kapi_kucuk not in ("x", "h", "y", "z"):
        raise ValueError("sadece x, h, y veya z kapilari destekleniyor")
    if baslangic not in (0, 1):
        raise ValueError("baslangic durumu 0 veya 1 olmali")

    qc = QuantumCircuit(1, 1)
    if baslangic == 1:
        qc.x(0)

    if kapi_kucuk == "x":
        qc.x(0)
    elif kapi_kucuk == "h":
        qc.h(0)
    elif kapi_kucuk == "y":
        qc.y(0)
    elif kapi_kucuk == "z":
        qc.z(0)

    # olcum yapmadan once durum vektorunden tam olasiliklari aliyorum
    # yoksa olcum eklenince Statevector hata verir
    durum = Statevector.from_instruction(qc)
    ham_olasilik = durum.probabilities_dict()
    olasiliklar = {str(k): round(float(v), 4) for k, v in ham_olasilik.items()}

    qc.measure(0, 0)
    sayimlar = _ornekleyici_calistir(qc, tekrar=tekrar, kayit_adi="c")

    return {
        "olasiliklar": olasiliklar,
        "sayimlar": sayimlar,
        "devre": str(qc.draw(output="text")),
    }


def rastgele_sayi_uret(bit_sayisi: int = 4) -> tuple:
    if not (1 <= bit_sayisi <= 16):
        raise ValueError("bit sayisi 1 ile 16 arasinda olmali")

    # her kubite hadamard koyup tek sefer olcunce gercek rastgele bit dizisi cikiyo
    qc = QuantumCircuit(bit_sayisi, bit_sayisi)
    for i in range(bit_sayisi):
        qc.h(i)
        qc.measure(i, i)

    sayimlar = _ornekleyici_calistir(qc, tekrar=1, kayit_adi="c")
    bit_dizisi = next(iter(sayimlar.keys()))
    sayi = int(bit_dizisi, 2)

    return sayi, bit_dizisi, str(qc.draw(output="text"))
