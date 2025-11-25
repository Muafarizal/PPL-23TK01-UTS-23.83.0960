import pyautogui
import time
import sys

# ==============================================================================
# KONFIGURASI KEAMANAN (WAJIB)
# ==============================================================================
# Geser mouse paksa ke POJOK KIRI ATAS untuk mematikan program
pyautogui.FAILSAFE = True 

print("=== ULTIMATE AFK AUTOMATION ===")
print("Fitur 1: Auto-Scroll (Membaca)")
print("Fitur 2: Mouse Keeper (Anti-Sleep)")
print("Fitur 3: Interval Clicker (Auto-Click di Puncak)")
print("\n[!] PERINGATAN: Program akan MENG-KLIK mouse anda.")
print("[!] Pastikan kursor diarahkan ke area aman (jangan di tombol delete!).")
print("[!] Mulai dalam 5 detik...")
time.sleep(5)

indent = 0
indentIncreasing = True

try:
    start_x, start_y = pyautogui.position()

    while True:
        # 1. LOGIKA ZIGZAG
        if indentIncreasing:
            indent = indent + 1
            if indent == 20: 
                indentIncreasing = False
        else:
            indent = indent - 1
            if indent == 0:
                indentIncreasing = True

        # ---------------------------------------------------------
        # FITUR OTOMASI
        # ---------------------------------------------------------

        # FITUR 1: AUTO-SCROLL (Dikontrol Fase Naik/Turun)
        if indentIncreasing:
            pyautogui.scroll(-5) # Scroll Bawah
        else:
            pyautogui.scroll(2)  # Scroll Atas (Review)

        # FITUR 2: MOUSE KEEPER (Dikontrol Nilai Indent)
        # Mouse bergerak kanan-kiri sesuai angka zigzag
        offset_x = indent * 3 
        pyautogui.moveTo(start_x + offset_x, start_y)

        # FITUR 3: INTERVAL AUTO-CLICKER (Dikontrol Puncak Zigzag)
        # Logika: Hanya klik jika zigzag mencapai ujung kanan (nilai 20)
        click_status = ""
        if indent == 20:
            pyautogui.click() # <--- KLIK FISIK
            click_status = "[ >>> CLICK! <<< ]"

        # ---------------------------------------------------------
        # MONITORING
        # ---------------------------------------------------------
        bar = "█" * indent + "░" * (20 - indent)
        sys.stdout.write(f"\r|{bar}| Val: {indent} {click_status}      ")
        sys.stdout.flush()

        time.sleep(0.1)

except KeyboardInterrupt:
    print("\nProgram dihentikan user.")
except pyautogui.FailSafeException:
    print("\n[DARURAT] Program dimatikan paksa.")