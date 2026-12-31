#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Aşırı Dramatürjik Hesap Makinesi
Her işlem bir trajedi, her sonuç bir yürek acısıdır.
"""

import sys

def dramatik_hesapla(a, b, islem):
    try:
        if islem == "+":
            sonuc = a + b
            hikaye = f"Ey talihsiz sayılar! {a} ile {b} birbirine kavuştu, ama bu kavuşma {sonuc} adında yeni bir acı yarattı. Birleştiler, evet, ama mutlulukları kısa sürdü..."
        elif islem == "-":
            sonuc = a - b
            hikaye = f"Ayrılık saati! {a} sayısı, {b}'yi kaybetti. Geriye kalan {sonuc}, yalnızlığın soğuk nefesi gibi..."
        elif islem == "*":
            sonuc = a * b
            hikaye = f"Çoğalma! {a} ve {b} aşkla çoğaldı, ortaya {sonuc} tane kopya çıktı. Ama her kopya, aslının acısını taşıyor..."
        elif islem == "/":
            if b == 0:
                return "SIFIRA BÖLME! Bu, evrenin en büyük trajedisidir. Sayılar isyan etti, zaman durdu, her şey yok oldu!"
            sonuc = a / b
            hikaye = f"Bölünmüş ruhlar! {a} kendini {b} parçaya böldü, her parça {sonuc} kadar acı çekiyor."
        else:
            return "Bu işlem tanınmadı. Matematik bile şaşırdı, şairler ağladı."
        return f"Sonuç: {sonuc}\n\nHikaye:\n{hikaye}\n\n(Not: Bu hesap makinesi gerçekten çalışır. Dramatik kısım bonus.)"
    except Exception as e:
        return f"Bir felaket oldu: {e}. Matematik çöktü, biz de onunla."

if __name__ == "__main__":
    print("=== AŞIRI DRAMATÜRJİK HESAP MAKİNESİ ===")
    print("İki sayı ve bir işlem girin (+ - * /). Çıkmak için 'q'.")
    while True:
        try:
            giris = input("\nİşlem (sayı işlem sayı, örn: 5 + 3): ").strip()
            if giris.lower() == 'q':
                print("Elveda, talihsiz kullanıcı. Hesapların seni bekliyor...")
                break
            parcalar = giris.split()
            if len(parcalar) != 3:
                print("Doğru format: sayı işlem sayı")
                continue
            a = float(parcalar[0])
            islem = parcalar[1]
            b = float(parcalar[2])
            print(dramatik_hesapla(a, b, islem))
        except ValueError:
            print("Sayılar sayı olmalı, dostum. Matematik ağlıyor.")
        except KeyboardInterrupt:
            print("\nKaçtın! Ama trajedi devam ediyor...")
            break

# Gizli not: Bazen en büyük trajediler sessizce başlar, tıpkı bazı kararlar gibi.
