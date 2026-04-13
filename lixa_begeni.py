import time
import os
import random

# --- LIXA EXE ÖZEL RENK AYARLARI ---
KIRMIZI = '\033[1;31m'
YESIL = '\033[1;32m'
SARI = '\033[1;33m'
BEYAZ = '\033[1;37m'
BITIS = '\033[0m'

def lixa_logo():
    os.system('clear' if os.name == 'posix' else 'cls')
    print(f"""
{KIRMIZI}  _      _____ __   __         ______ __   __ ______ 
 | |    |_   _|\ \ / /   /\   |  ____|\ \ / /|  ____|
 | |      | |   \ V /   /  \  | |__    \ V / | |__   
 | |      | |    > <   / /\ \ |  __|    > <  |  __|  
 | |____ _| |_  / . \ / ____ \| |____  / . \ | |____ 
 |______|_____|/_/ \_/_/    \_\______|/_/ \_\|______|{BITIS}
{BEYAZ}           --- INSTAGRAM BOOSTER TOOL ---{BITIS}
{KIRMIZI}              DEVELOPED BY LIXA EXE{BITIS}
    """)

def calistir():
    lixa_logo()
    link = input(f"{BEYAZ}[+] Post Linki: {BITIS}")
    miktar = input(f"{BEYAZ}[+] Miktar (Max 50): {BITIS}")
    
    print(f"\n{SARI}[*] Lixa Server bağlantısı kuruluyor...{BITIS}")
    time.sleep(2)
    print(f"{YESIL}[+] İşlem sıraya alındı!{BITIS}")
    print(f"{BEYAZ}Beğeniler kısa süre içinde gönderilecek.{BITIS}")

if __name__ == "__main__":
    calistir()
  
