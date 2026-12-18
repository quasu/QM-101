# qm101 - kuantum hesap makinesi ve temel algoritmalar

qiskit ogrenirken yazdigim kucuk bir terminal projesi. icinde hem klasik toplama islemlerinin kuantum devre karsiliklari (yarim toplayici, tam toplayici, 2-bit toplayici) hem de tek kubit kapilari, rastgele sayi uretimi, bell durumu, deutsch-jozsa ve grover algoritmalari var.

qiskit 2.x surumuyle yazildi (`StatevectorSampler` ve `Statevector` kullaniyor, ayri `qiskit_aer` kurulumuna gerek yok).

## kurulum

```bash
pip install -r requirements.txt
```

## calistirma

interaktif menu icin:

```bash
python main.py
```

tum islemleri ve devre cizimlerini tek seferde gormek icin demo modu:

```bash
python main.py --demo
```

## dosyalar

- [hesap_makinesi.py](hesap_makinesi.py): yarim toplayici, tam toplayici, 2-bit ripple-carry toplayici, tek kubit kapi simulasyonu ve kuantum rastgele sayi uretici.
- [algoritmalar.py](algoritmalar.py): bell durumu (dolaniklik), deutsch-jozsa ve 2 kubitlik grover arama algoritmasi.
- [main.py](main.py): terminal menusu ve `--demo` modu.

## ogrenirken aldigim kisa notlar

- qiskit bit siralamasini tersten okuyor (en sagdaki karakter `q0` ya da `c[0]`). ilk basta grover ve toplayicilarda bitlerin yeri bu yuzden karisabiliyor.
- `Statevector.from_instruction(qc)` olcumden once cagrilmali, yoksa hata veriyor.
- 2 kubitlik grover aramasinda tek iterasyon hedef durumu %100 olasilikla yakalamaya yetiyor.

## ornek cikti (`python main.py --demo`)

```text
=== qm101 kuantum hesap makinesi ve algoritmalar demosu ===

1) kuantum yarim toplayici (a=1, b=1)
sonuc -> toplam: 0, elde: 1
olcum sayimlari: {'10': 1024}
     ┌───┐ ░                 ░       
q_0: ┤ X ├─░───■─────────■───░───────
     ├───┤ ░   │         │   ░       
q_1: ┤ X ├─░───┼────■────■───░───────
     └───┘ ░ ┌─┴─┐┌─┴─┐  │   ░ ┌─┐   
q_2: ──────░─┤ X ├┤ X ├──┼───░─┤M├───
           ░ └───┘└───┘┌─┴─┐ ░ └╥┘┌─┐
q_3: ──────░───────────┤ X ├─░──╫─┤M├
           ░           └───┘ ░  ║ └╥┘
c: 2/═══════════════════════════╩══╩═
                                0  1 

2) kuantum tam toplayici (a=1, b=1, elde_giris=1)
sonuc -> toplam: 1, elde_cikis: 1
olcum sayimlari: {'11': 1024}
     ┌───┐ ░                                ░       
q_0: ┤ X ├─░───■──────────────■────■────────░───────
     ├───┤ ░   │              │    │        ░       
q_1: ┤ X ├─░───┼────■─────────■────┼────■───░───────
     ├───┤ ░   │    │         │    │    │   ░       
q_2: ┤ X ├─░───┼────┼────■────┼────■────■───░───────
     └───┘ ░ ┌─┴─┐┌─┴─┐┌─┴─┐  │    │    │   ░ ┌─┐   
q_3: ──────░─┤ X ├┤ X ├┤ X ├──┼────┼────┼───░─┤M├───
           ░ └───┘└───┘└───┘┌─┴─┐┌─┴─┐┌─┴─┐ ░ └╥┘┌─┐
q_4: ──────░────────────────┤ X ├┤ X ├┤ X ├─░──╫─┤M├
           ░                └───┘└───┘└───┘ ░  ║ └╥┘
c: 2/══════════════════════════════════════════╩══╩═
                                               0  1 

3) kuantum 2-bit toplayici (2 + 3)
sonuc: 5 (ikili: 101)
olcum sayimlari: {'101': 1024}
           ░                                               ░          
q_0: ──────░───■───────────────────■───────────────────────░──────────
     ┌───┐ ░   │                   │                       ░          
q_1: ┤ X ├─░───┼────■──────────────┼────■─────────■────────░──────────
     ├───┤ ░   │    │              │    │         │        ░          
q_2: ┤ X ├─░───┼────┼────■─────────■────┼─────────┼────────░──────────
     ├───┤ ░   │    │    │         │    │         │        ░          
q_3: ┤ X ├─░───┼────┼────┼────■────┼────■─────────┼────■───░──────────
     └───┘ ░ ┌─┴─┐  │  ┌─┴─┐  │    │    │         │    │   ░ ┌─┐      
q_4: ──────░─┤ X ├──┼──┤ X ├──┼────┼────┼─────────┼────┼───░─┤M├──────
           ░ └───┘  │  └───┘  │  ┌─┴─┐  │         │    │   ░ └╥┘      
q_5: ──────░────────┼─────────┼──┤ X ├──┼────■────■────■───░──╫───────
           ░      ┌─┴─┐     ┌─┴─┐└───┘  │  ┌─┴─┐  │    │   ░  ║ ┌─┐   
q_6: ──────░──────┤ X ├─────┤ X ├───────┼──┤ X ├──┼────┼───░──╫─┤M├───
           ░      └───┘     └───┘     ┌─┴─┐└───┘┌─┴─┐┌─┴─┐ ░  ║ └╥┘┌─┐
q_7: ──────░──────────────────────────┤ X ├─────┤ X ├┤ X ├─░──╫──╫─┤M├
           ░                          └───┘     └───┘└───┘ ░  ║  ║ └╥┘
c: 3/═════════════════════════════════════════════════════════╩══╩══╩═
                                                              0  1  2 

4) tek kubit kapi simulasyonu (|0> durumuna h kapisi)
teorik olasiliklar: {'0': 0.5, '1': 0.5}
olcum sayimlari: {'1': 505, '0': 519}
     ┌───┐┌─┐
  q: ┤ H ├┤M├
     └───┘└╥┘
c: 1/══════╩═
           0 

5) kuantum rastgele sayi uretici (4 bit)
uretilen bitler: 0000 -> onluk sayi: 0
     ┌───┐┌─┐         
q_0: ┤ H ├┤M├─────────
     ├───┤└╥┘┌─┐      
q_1: ┤ H ├─╫─┤M├──────
     ├───┤ ║ └╥┘┌─┐   
q_2: ┤ H ├─╫──╫─┤M├───
     ├───┤ ║  ║ └╥┘┌─┐
q_3: ┤ H ├─╫──╫──╫─┤M├
     └───┘ ║  ║  ║ └╥┘
c: 4/══════╩══╩══╩══╩═
           0  1  2  3 

6) bell durumu (dolaniklik)
olcum sayimlari: {'00': 520, '11': 504}
        ┌───┐      ░ ┌─┐   
   q_0: ┤ H ├──■───░─┤M├───
        └───┘┌─┴─┐ ░ └╥┘┌─┐
   q_1: ─────┤ X ├─░──╫─┤M├
             └───┘ ░  ║ └╥┘
meas: 2/══════════════╩══╩═
                      0  1 

7) deutsch-jozsa algoritmasi (dengeli fonksiyon, 3 kubit)
algoritma karari: dengeli
olcum sayimlari: {'111': 1024}
     ┌───┐      ░                 ░ ┌───┐┌─┐      
q_0: ┤ H ├──────░───■─────────────░─┤ H ├┤M├──────
     ├───┤      ░   │             ░ ├───┤└╥┘┌─┐   
q_1: ┤ H ├──────░───┼────■────────░─┤ H ├─╫─┤M├───
     ├───┤      ░   │    │        ░ ├───┤ ║ └╥┘┌─┐
q_2: ┤ H ├──────░───┼────┼────■───░─┤ H ├─╫──╫─┤M├
     ├───┤┌───┐ ░ ┌─┴─┐┌─┴─┐┌─┴─┐ ░ └───┘ ║  ║ └╥┘
q_3: ┤ X ├┤ H ├─░─┤ X ├┤ X ├┤ X ├─░───────╫──╫──╫─
     └───┘└───┘ ░ └───┘└───┘└───┘ ░       ║  ║  ║ 
c: 3/═════════════════════════════════════╩══╩══╩═
                                          0  1  2 

8) grover arama algoritmasi (hedef: 10)
hedef: 10, en cok olculen: 10
olcum sayimlari: {'10': 1024}
        ┌───┐ ░ ┌───┐   ┌───┐ ░ ┌───┐┌───┐   ┌───┐┌───┐ ░  ░ ┌─┐   
   q_0: ┤ H ├─░─┤ X ├─■─┤ X ├─░─┤ H ├┤ X ├─■─┤ X ├┤ H ├─░──░─┤M├───
        ├───┤ ░ └───┘ │ └───┘ ░ ├───┤├───┤ │ ├───┤├───┤ ░  ░ └╥┘┌─┐
   q_1: ┤ H ├─░───────■───────░─┤ H ├┤ X ├─■─┤ X ├┤ H ├─░──░──╫─┤M├
        └───┘ ░               ░ └───┘└───┘   └───┘└───┘ ░  ░  ║ └╥┘
meas: 2/══════════════════════════════════════════════════════╩══╩═
                                                              0  1 
```
