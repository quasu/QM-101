from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister
from qiskit.primitives import StatevectorSampler


def _ornekleyici_calistir(devre: QuantumCircuit, tekrar: int = 1024, kayit_adi: str = "meas") -> dict:
    ornekleyici = StatevectorSampler()
    is_parcacigi = ornekleyici.run([devre], shots=tekrar)
    sonuc = is_parcacigi.result()[0]
    veri = getattr(sonuc.data, kayit_adi)
    return veri.get_counts()


def bell_durumu(tekrar: int = 1024) -> dict:
    # dolanikligin en temel hali: 2 kubit alip ilkine h, sonra ikisine cx uyguluyoruz
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure_all()

    # measure_all otomatik olarak "meas" isimli klasik kayit aciyo
    sayimlar = _ornekleyici_calistir(qc, tekrar=tekrar, kayit_adi="meas")

    return {
        "sayimlar": sayimlar,
        "devre": str(qc.draw(output="text")),
    }


def deutsch_jozsa(fonksiyon_tipi: str = "dengeli", n_kubit: int = 3, tekrar: int = 1024) -> dict:
    tip = fonksiyon_tipi.strip().lower()
    if tip not in ("sabit_0", "sabit_1", "dengeli"):
        raise ValueError("fonksiyon tipi sabit_0, sabit_1 veya dengeli olmali")
    if not (1 <= n_kubit <= 6):
        raise ValueError("n_kubit 1 ile 6 arasinda olmali")

    # n giris kubiti + 1 yardimci kubit (ancilla)
    q = QuantumRegister(n_kubit + 1, "q")
    c = ClassicalRegister(n_kubit, "c")
    qc = QuantumCircuit(q, c)

    # yardimci kubiti |-> durumuna cekiyoruz (once x sonra h)
    qc.x(q[n_kubit])
    qc.h(q[n_kubit])

    # tum giris kubitlerini superpozisyona aliyoruz
    for i in range(n_kubit):
        qc.h(q[i])

    qc.barrier()

    # kara kutu (oracle) kismi
    if tip == "sabit_0":
        # f(x) = 0 icin hicbir sey yapmaya gerek yok
        pass
    elif tip == "sabit_1":
        # f(x) = 1 icin yardimci kubiti ters ceviriyoruz
        qc.x(q[n_kubit])
    elif tip == "dengeli":
        # yarisi 0 yarisi 1 ciksin diye her giris kubitinden yardimciya cnot cekiyoruz
        for i in range(n_kubit):
            qc.cx(q[i], q[n_kubit])

    qc.barrier()

    # girislere tekrar hadamard uygulayip olcuyoruz
    for i in range(n_kubit):
        qc.h(q[i])
        qc.measure(q[i], c[i])

    sayimlar = _ornekleyici_calistir(qc, tekrar=tekrar, kayit_adi="c")
    en_cok = max(sayimlar, key=sayimlar.get)

    # eger tum girisler 000... gelirse fonksiyon kesin sabittir, yoksa dengelidir
    karar = "sabit" if en_cok == ("0" * n_kubit) else "dengeli"

    return {
        "karar": karar,
        "sayimlar": sayimlar,
        "devre": str(qc.draw(output="text")),
    }


def grover_arama(hedef: str = "11", tekrar: int = 1024) -> dict:
    hedef_temiz = hedef.strip()
    if hedef_temiz not in ("00", "01", "10", "11"):
        raise ValueError("2 kubitlik grover icin hedef 00, 01, 10 veya 11 olmali")

    qc = QuantumCircuit(2)

    # 1. adim: tum olasiliklari esit dagit (superpozisyon)
    qc.h([0, 1])
    qc.barrier()

    # 2. adim: oracle (aradigimiz durumun fazini -1 yapiyoruz)
    # onemli not: qiskit bit siralamasinda en soldaki karakter q1, en sagdaki q0 oluyo
    # yani hedef[0] -> q[1], hedef[1] -> q[0]
    if hedef_temiz[1] == "0":
        qc.x(0)
    if hedef_temiz[0] == "0":
        qc.x(1)

    qc.cz(0, 1)

    if hedef_temiz[1] == "0":
        qc.x(0)
    if hedef_temiz[0] == "0":
        qc.x(1)

    qc.barrier()

    # 3. adim: diffuser (ortalamaya gore ters cevirme / genlik buyutme)
    # 2 kubitte tek iterasyon %100 olasilikla hedefi bulmaya yetiyor
    qc.h([0, 1])
    qc.x([0, 1])
    qc.cz(0, 1)
    qc.x([0, 1])
    qc.h([0, 1])

    qc.barrier()
    qc.measure_all()

    sayimlar = _ornekleyici_calistir(qc, tekrar=tekrar, kayit_adi="meas")
    bulunan = max(sayimlar, key=sayimlar.get)

    return {
        "hedef": hedef_temiz,
        "bulunan": bulunan,
        "sayimlar": sayimlar,
        "devre": str(qc.draw(output="text")),
    }
