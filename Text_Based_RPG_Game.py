# Ivandi Astin Kaya / 50240075 / Semester 2 / Algoritma Pemrograman 2
import time
import random
import sys

# Fungsi efek ketikan
def cetak_lambat(teks, jeda=0.015): 
    for karakter in teks:
        print(karakter, end='', flush=True)
        time.sleep(jeda)
    print()

def cetak_cepat(teks): 
    cetak_lambat(teks, jeda=0.0065)
    
# Kelas Barang
class Barang:
    def __init__(self, nama, jenis, efek = 0, harga = 0, jenis_senjata = None): 
        self.nama = nama
        self.jenis = jenis  # Untuk potion, armor, weapon 
        self.efek = efek
        self.harga = harga
        self.jenis_senjata = jenis_senjata # Untuk weapon (melee/ranged)

# Kelas Pemain
class Pahlawan:
    def __init__(self, nama, kelas_pahlawan):
        self.nama = nama
        self.kelas_pahlawan = kelas_pahlawan
        self.uang = 0
        self.daftar_barang = [Barang("Potion Darah", "potion", efek=15)] * 3 + [Barang("Potion Mana", "potion", efek=10)] * 3
        self.senjata = None
        self.armor = None
        self.cooldown_skill = 0

        if kelas_pahlawan == "Warrior":
            self.nyawa_maksimum = 50.0
            self.pertahanan = 1
            self.mana_maksimum = 30
            self.jenis_senjata = "melee"
        elif kelas_pahlawan == "Mage":
            self.nyawa_maksimum = 50.0
            self.pertahanan = 1
            self.mana_maksimum = 50
            self.jenis_senjata = "ranged"
        elif kelas_pahlawan == "Tank":
            self.nyawa_maksimum = 75.0
            self.pertahanan = 2
            self.mana_maksimum = 30
            self.jenis_senjata = "melee"

        self.nyawa = self.nyawa_maksimum
        self.mana = self.mana_maksimum
        self.perisai = 0
        self.posisi = (2, 0)
        
    def hitung_potion(pahlawan):
        jumlah_potion_darah = 0
        jumlah_potion_mana = 0
        for barang in pahlawan.daftar_barang:
            if barang.nama == "Potion Darah":
                jumlah_potion_darah += 1
            elif barang.nama == "Potion Mana":
                jumlah_potion_mana += 1
        return jumlah_potion_darah, jumlah_potion_mana

    def tampilkan_status(self): 
        print(f"| {self.nama} | Darah: {self.nyawa:.1f}/{self.nyawa_maksimum} | Mana: {self.mana}/{self.mana_maksimum} | Uang: {self.uang} |")
        print(f"| Pertahanan: {self.pertahanan} (+{self.armor.efek if self.armor else 0}) |")
        if self.senjata:
            print(f"| Senjata: {self.senjata.nama} (Efek: x{self.senjata.efek} damage) |")
        else:
            print("| Senjata: Senjata pemula | ")
        if self.kelas_pahlawan == "Warrior":
            if self.cooldown_skill == 0:
                print("| Skill: Siap digunakan ✅ | Mana cost: 15 |")
            else:
                print(f"| Cooldown skill: {self.cooldown_skill} giliran 🔄 | Mana cost: 15 |")
        elif self.kelas_pahlawan == "Mage":
            if self.cooldown_skill == 0:
                print("| Skill: Siap digunakan ✅ | Mana cost: 20 |")
            else:
                print(f"| Cooldown skill: {self.cooldown_skill} giliran 🔄 | Mana cost: 20 |")
        else:
            if self.cooldown_skill == 0:
                print("| Skill: Siap digunakan ✅ | Mana cost: 15 |")
            else:
                print(f"| Cooldown skill: {self.cooldown_skill} giliran 🔄 | Mana cost: 15 |")
        jumlah_potion_darah, jumlah_potion_mana = Pahlawan.hitung_potion(self)
        print(f"| Potion Darah: {jumlah_potion_darah} | Potion Mana: {jumlah_potion_mana} |")

    def terima_serangan(self, jumlah_serangan): 
        if self.perisai > 0:
            cetak_cepat("🛡️ Perisai menyerap semua damage!")
            self.perisai = 0
            return
        total_pertahanan = self.pertahanan + (self.armor.efek if self.armor else 0)
        serangan_bersih = max(0, float(jumlah_serangan) - float(total_pertahanan))
        self.nyawa -= serangan_bersih
        cetak_cepat(f"Anda menerima {serangan_bersih:.1f} damage!")
        
    def serang(self): 
        hasil_dadu = random.randint(1, 6)
        cetak_cepat(f"🎲 Anda melempar dadu dan mendapat angka {hasil_dadu}!")
        crit = 1.0
        if random.random() < 0.3:  # 30% chance for critical hit
            crit = 1.3
            print("💥 Serangan anda KRITIKAL!!! 💥")
        efek_weapon = self.senjata.efek if self.senjata else 1.0
        jumlah_serangan = hasil_dadu * crit * efek_weapon
        cetak_cepat(f"Total damage ke musuh: {jumlah_serangan:.1f}")
        return jumlah_serangan

    def gunakan_skill(self): 
        if self.cooldown_skill > 0:
            cetak_lambat("Skill masih cooldown! ⏳")
            return 0
        if self.kelas_pahlawan == "Warrior":
            if self.mana < 15:
                cetak_lambat("Mana tidak cukup! ❌")
                return 0
            self.mana -= 15
            hasil_dadu = random.randint(1, 6)
            pengali = {1: 1.2, 2: 1.4, 3: 1.6, 4: 1.8, 5: 2.0, 6: 3.0}[hasil_dadu]
            crit = 1.0
            if random.random() < 0.3:
                crit = 1.3
                cetak_cepat(f"💥 Skill KRITIKAL! Damage: {hasil_dadu} x {pengali} x 1.3")
            else:
                cetak_cepat(f"🎲 Warrior skill! Dadu = {hasil_dadu}, damage x{pengali}")
            efek_weapon = self.senjata.efek if self.senjata else 1.0
            jumlah_serangan = hasil_dadu * pengali * crit * efek_weapon
            cetak_cepat(f"Total damage skill ke musuh: {jumlah_serangan:.1f}")
            self.cooldown_skill = 3
            return jumlah_serangan
        elif self.kelas_pahlawan == "Mage":
            if self.mana < 20:
                cetak_lambat("Mana tidak cukup! ❌")
                return 0
            self.mana -= 20
            hasil_dadu = random.randint(1, 6)
            if hasil_dadu in [1, 2]:
                skill = 5.0
            elif hasil_dadu in [3, 4]:
                skill = 7.0
            elif hasil_dadu == 5:
                skill = 10.0
            else:
                skill = 20.0
                print("💥💥💥 DUUUUUAAAAAARRRRRRR 💥💥💥")
            crit = 1.0
            if random.random() < 0.3:
                crit = 1.3
                cetak_cepat(f"💥 Skill KRITIKAL! Dadu = {hasil_dadu}, Damage x 1.3")
            else:
                cetak_cepat(f"🎲 Mage skill! Dadu = {hasil_dadu}, damage = {skill}")
            efek_weapon = self.senjata.efek if self.senjata else 1.0
            jumlah_serangan = skill * crit * efek_weapon
            cetak_cepat(f"Total damage skill ke musuh: {jumlah_serangan}")
            self.cooldown_skill = 3
            return jumlah_serangan
        elif self.kelas_pahlawan == "Tank":
            if self.mana < 15:
                cetak_lambat("Mana tidak cukup! ❌")
                return 0
            self.mana -= 15
            hasil_dadu = random.randint(1, 6)
            if hasil_dadu % 2 == 1:
                self.perisai = 3
                cetak_cepat(f"🛡️ Dadu = {hasil_dadu}, Tank mendapatkan perisai sebesar 3!")
            else:
                self.perisai = 999
                cetak_cepat(f"🛡️ Dadu = {hasil_dadu}, Tank tidak terkena damage sama sekali!")
            self.cooldown_skill = 3
            return 0

    def minum_potion(self, jenis_potion): 
        for barang in self.daftar_barang:
            if jenis_potion == "darah" and barang.nama == "Potion Darah":
                self.nyawa = min(self.nyawa_maksimum, self.nyawa + barang.efek)
                self.daftar_barang.remove(barang)
                cetak_cepat(f"💉 Darah Anda bertambah sebanyak: {barang.efek}!")
                return True
            elif jenis_potion == "mana" and barang.nama == "Potion Mana":
                self.mana = min(self.mana_maksimum, self.mana + barang.efek)
                self.daftar_barang.remove(barang)
                cetak_cepat(f"🧪 Mana Anda bertambah sebanyak: {barang.efek}!")
                return True
        cetak_lambat("Potion Anda sudah habis! ❌")
        return False

# Kelas Musuh
class Musuh:
    def __init__(self, jenis_musuh):
        self.jenis_musuh = jenis_musuh
        self.giliran = 0
        if jenis_musuh == "biasa":
            self.nyawa_maksimum = 30.0
        elif jenis_musuh == "elit":
            self.nyawa_maksimum = 60.0
        elif jenis_musuh == "boss":
            self.nyawa_maksimum = 90.0
        self.nyawa = self.nyawa_maksimum

    def serang(self): 
        hasil_dadu = random.randint(1, 6)
        if self.jenis_musuh == "biasa":
            cetak_cepat(f"🐺 Musuh biasa melempar dadu dan mendapat angka: {hasil_dadu}!") 
        elif self.jenis_musuh == "elit":
            cetak_cepat(f"👹 Musuh elit melempar dadu dan mendapat angka: {hasil_dadu}!")
        else:
            cetak_cepat(f"👑 Boss melempar dadu dan mendapat angka: {hasil_dadu}!")
        jumlah_serangan = float(hasil_dadu)
        # Skill musuh elit: tiap 3 turn, damage 7 (bisa critical)
        if self.jenis_musuh == "elit" and self.giliran % 3 == 0 and self.giliran > 0:
            jumlah_serangan = 7.0
            if random.random() < 0.2:
                jumlah_serangan *= 1.3
                print(f"💥 Skill Elit KRITIKAL! Damage: 7.0 x 1.3 = {jumlah_serangan:.1f}")
            else:
                cetak_cepat(f"🔥 Musuh elit menggunakan skill! Damage: 7.0")
        # Skill musuh boss: tiap 3 turn, damage 8 (bisa critical)
        elif self.jenis_musuh == "boss" and self.giliran % 3 == 0 and self.giliran > 0: 
            jumlah_serangan = 8.0
            if random.random() < 0.2:
                jumlah_serangan *= 1.3
                print(f"💥 Skill Boss KRITIKAL! Damage: 8.0 x 1.3 = {jumlah_serangan:.1f}")
            else:
                cetak_cepat("🔥 Boss menggunakan skill! Damage: 8.0")
            # Jika darah boss <= 30, damage skill dikali 1.5
            if self.nyawa <= 30.0: # Ini untuk skill
                jumlah_serangan *= 1.5
                cetak_cepat(f"💢 Boss marah besar! Damage meningkat x1.5! Total damage: {jumlah_serangan:.1f}")
        else:
            # Serangan biasa (bisa critical untuk semua musuh)
            if random.random() < 0.2:
                jumlah_serangan *= 1.3
                print("💥 Musuh mendaratkan serangan KRITIKAL!!! 💥")
            # Jika boss dan darah <= 30, damage serangan biasa dikali 1.5
            if self.jenis_musuh == "boss" and self.nyawa <= 30.0: # Ini untuk serangan biasa
                jumlah_serangan *= 1.5
                cetak_cepat(f"💢 Boss marah besar! Damage meningkat x1.5! Total damage: {jumlah_serangan:.1f}")
        self.giliran += 1
        return jumlah_serangan

PETA = [
    ["Elit", "Musuh", "Boss"],     # (0,0) (0,1) (0,2)
    ["Musuh", "Musuh", "Musuh"],   # (1,0) (1,1) (1,2)
    ["Awal", "Musuh", "Toko"]      # (2,0) (2,1) (2,2)
]
lokasi_selesai = {}

def tampilkan_peta(pahlawan): 
    cetak_lambat("\nPETA:")
    nomor_baris = 0
    while nomor_baris < len(PETA):
        deret = PETA[nomor_baris]
        baris_teks = ""
        nomor_kolom = 0
        while nomor_kolom < len(deret):
            posisi = (nomor_baris, nomor_kolom)
            if pahlawan.posisi == posisi:
                baris_teks += "[ X ] "
            elif lokasi_selesai.get(posisi):
                baris_teks += "[   ] "
            else:
                if posisi == (0, 0):
                    baris_teks += "[👹 ] "  # Elit
                elif posisi == (0, 2):
                    baris_teks += "[👑 ] "  # Boss
                elif posisi == (2, 2):
                    baris_teks += "[🛒 ] "  # Toko
                elif posisi == (2,0):
                    baris_teks += "[   ] "  # Titik awal
                else:
                    baris_teks += "[ ? ] "
            nomor_kolom += 1
        cetak_cepat(baris_teks)
        nomor_baris += 1
    cetak_cepat("\nKeterangan peta:")
    print("[👹]: Elit   [👑]: Boss   [🛒]: Toko   [X]: Posisi Anda")
    cetak_cepat(f"\n💰 Uang Anda saat ini: {pahlawan.uang}")
    cetak_cepat(f"\nDarah Anda saat ini: {pahlawan.nyawa:.1f}/{pahlawan.nyawa_maksimum}\n")

def pindah_pahlawan(pahlawan): 
    pergerakan = {"atas": (-1, 0), "bawah": (1, 0), "kiri": (0, -1), "kanan": (0, 1)}
    while True:
        tampilkan_peta(pahlawan)
        cetak_cepat("Ketik atas/bawah/kiri/kanan untuk bergerak, 'K' untuk keluar dari permainan:")
        perintah = input("> ").lower()
        if perintah == "k":
            cetak_lambat("\nApakah Anda yakin ingin keluar? Progress Anda tidak tersimpan (iya/tidak):")
            if input("> ").lower() == "iya":
                menu_awal()
                return
            else:
                continue
        if perintah in pergerakan:
            posisi_baru = (pahlawan.posisi[0] + pergerakan[perintah][0], pahlawan.posisi[1] + pergerakan[perintah][1])
            if 0 <= posisi_baru[0] < 3 and 0 <= posisi_baru[1] < 3:
                # Validasi pergerakan
                if (pahlawan.posisi == (2, 0) and posisi_baru in [(1, 0), (2, 1)]) or \
                   (pahlawan.posisi == (2, 1) and posisi_baru in [(2, 0), (1, 1), (2, 2)]) or \
                   (pahlawan.posisi == (2, 2) and posisi_baru in [(2, 1), (1, 2)]) or \
                   (pahlawan.posisi == (1, 0) and posisi_baru in [(0, 0), (2, 0), (1, 1)]) or \
                   (pahlawan.posisi == (1, 1) and posisi_baru in [(1, 0), (1, 2), (0, 1), (2, 1)]) or \
                   (pahlawan.posisi == (1, 2) and posisi_baru in [(0, 2), (2, 2), (1, 1)]) or \
                   (pahlawan.posisi == (0, 0) and posisi_baru in [(1, 0), (0, 1)]) or \
                   (pahlawan.posisi == (0, 1) and posisi_baru in [(0, 0), (0, 2), (1, 1)]) or \
                   (pahlawan.posisi == (0, 2) and posisi_baru in [(0, 1), (1, 2)]):
                    pahlawan.posisi = posisi_baru
                    return
            cetak_lambat("\nTolong masukan perintah yang valid.")
        else:
            cetak_lambat("\nTolong masukan perintah yang valid.")

def pertarungan(pahlawan, jenis_musuh):
    musuh = Musuh(jenis_musuh)
    cetak_cepat(f"\n⚔️  Pertarungan dimulai melawan musuh {jenis_musuh.upper()}!") 
    while musuh.nyawa > 0 and pahlawan.nyawa > 0:
        print("\n------------------------------------")
        pahlawan.tampilkan_status()
        print("------------------------------------")
        print(f"| Darah Musuh: {musuh.nyawa:.1f}/{musuh.nyawa_maksimum} |")
        print("------------------------------------")
        print()
        cetak_lambat("1. Menyerang ⚔️\n2. Menggunakan skill 💥\n3. Minum potion darah 🩸\n4. Minum potion mana 💧\n5. Mundur 🏃")
        print()
        cetak_lambat("Pilih opsi (1-5):")
        pilihan = input("> ")
        print()
        if pilihan == "1":
            jumlah_serangan = pahlawan.serang()
            musuh.nyawa -= jumlah_serangan
            cetak_cepat(f"Seranganmu mengenai musuh sebesar {jumlah_serangan:.1f} damage!") 
        elif pilihan == "2":
            jumlah_serangan = pahlawan.gunakan_skill()
            if jumlah_serangan > 0:
                musuh.nyawa -= jumlah_serangan
                cetak_cepat(f"Skill mengenai musuh sebesar {jumlah_serangan:.1f} damage!")
        elif pilihan == "3":
            pahlawan.minum_potion("darah")
        elif pilihan == "4":
            pahlawan.minum_potion("mana")
        elif pilihan == "5":
            cetak_lambat("Anda memilih untuk mundur... 🏃")
            return False
        else:
            cetak_lambat("\nInput tidak valid! ❌")
            continue

        if musuh.nyawa > 0:
            jumlah_serangan = musuh.serang()
            pahlawan.terima_serangan(jumlah_serangan)
            pahlawan.mana = min(pahlawan.mana_maksimum, pahlawan.mana + 5)
            if pahlawan.cooldown_skill > 0:
                pahlawan.cooldown_skill -= 1
        else:
            print()
            cetak_cepat("🎉 Musuh telah dikalahkan!") 
            if jenis_musuh == "biasa":
                pahlawan.uang += 5
            elif jenis_musuh == "elit":
                pahlawan.uang += 10
            elif jenis_musuh == "boss":
                pahlawan.uang += 20
            return True
        if pahlawan.nyawa <= 0:
            cetak_lambat("☠️  Anda telah dikalahkan...⚰️  Permainan selesai.")
            cetak_lambat("TERIMA KASIH TELAH BERMAIN! 🙏, Sampai bertemu di lain waktu! 👋") 
            sys.exit()

daftar_barang_toko = [ # Daftar barang toko dan peti misterius
    Barang("Potion Darah", "potion", efek=15, harga=3),
    Barang("Potion Mana", "potion", efek=10, harga=3),
    Barang("Armor Perak", "armor", efek=2, harga=12),
    Barang("Armor Baja", "armor", efek=1, harga=10),
    Barang("Pedang Excalibur", "weapon", efek=1.5, harga=12, jenis_senjata="melee"),
    Barang("Pedang Gilgamesh", "weapon", efek=1.3, harga=10, jenis_senjata="melee"),
    Barang("Tongkat Wistoria", "weapon", efek=1.5, harga=12, jenis_senjata="ranged"),
    Barang("Tongkat Eldenfeld", "weapon", efek=1.3, harga=10, jenis_senjata="ranged"),
]

def toko(pahlawan): 
    cetak_cepat("\n🛒 Selamat datang di toko!")
    cetak_cepat("Toko ini menjual berbagai barang untuk membantu petualanganmu.")
    cetak_cepat("Silahkan menikmati barang unggulan toko kami.")
    cetak_cepat("Selamat berbelanja! 🎊")
    barang_toko = [daftar_barang_toko[0], daftar_barang_toko[1]] + random.sample(daftar_barang_toko[2:], 3)
    while True:
        cetak_cepat(f"\n💰 Uang Anda tersisa: {pahlawan.uang}")
        jumlah_potion_darah, jumlah_potion_mana = Pahlawan.hitung_potion(pahlawan)
        cetak_cepat(f"\nPotion Darah: {jumlah_potion_darah}\nPotion Mana: {jumlah_potion_mana}")
        print()
        cetak_lambat("Barang yang tersedia:")
        print("--------------------------------")
        nomor = 1
        for barang in barang_toko:
            efek_teks = ""
            if barang.jenis == "potion":
                efek_teks = f"(Efek: +{barang.efek} {'nyawa' if barang.nama == 'Potion Darah' else 'mana'})"
            elif barang.jenis == "armor":
                efek_teks = f"(Efek: +{barang.efek} pertahanan)"
            elif barang.jenis == "weapon":
                efek_teks = f"(Efek: x{barang.efek} damage, tipe: {barang.jenis_senjata})"
            print(f"{nomor}. {barang.nama} ({barang.jenis}) - Harga: {barang.harga} uang {efek_teks}")
            nomor += 1
        print("R. Refresh toko (Harga: 2 uang) 🔄")
        print("0. Keluar dari toko 👋")
        print("--------------------------------")
        cetak_lambat("Pilih barang yang ingin dibeli (1-5) atau Refresh (R) atau Keluar (0):")
        pilihan = input("> ")
        if pilihan == "0":
            cetak_lambat("\nTerima kasih telah berbelanja di toko kami!")
            cetak_lambat("Sampai bertemu di lain waktu. 👋" )
            cetak_lambat(" . . . ")
            cetak_lambat("Secara tiba-tiba..., toko menghilang secara misterius! 👻😱")
            break
        elif pilihan == "r":
            if pahlawan.uang >= 2:
                pahlawan.uang -= 2
                barang_toko = [daftar_barang_toko[0], daftar_barang_toko[1]] + random.sample(daftar_barang_toko[2:], 3)
                cetak_cepat("\nBarang di toko telah di-refresh!")
                continue
            else:
                cetak_lambat("\nUang Anda tidak cukup untuk refresh! ❌")
                continue
        try:
            nomor_barang = int(pilihan) - 1
            if 0 <= nomor_barang < len(barang_toko):
                barang = barang_toko[nomor_barang]
                # Cek jika barang adalah senjata dan tidak sesuai kelas
                if barang.jenis == "weapon" and barang.jenis_senjata != pahlawan.jenis_senjata:
                    cetak_cepat("\nPenjual toko tidak menyarankan Anda membeli senjata ini karena tidak sesaui dengan kelas pahlawan Anda. ❌\nSilahkan pilih barang lain. 🙏")
                    continue
                if pahlawan.uang >= barang.harga:
                    pahlawan.uang -= barang.harga
                    if barang.jenis == "potion":
                        pahlawan.daftar_barang.append(barang)
                        cetak_cepat(f"\nAnda membeli {barang.nama}! 💸")
                    elif barang.jenis == "armor":
                        cetak_cepat(f"\nAnda membeli {barang.nama}! 💸")
                        cetak_cepat(f"Apakah ingin langsung dipakai {barang.nama}? (iya/tidak):")
                        if input("> ").lower() == "iya":
                            pahlawan.armor = barang
                            cetak_cepat(f"\nAnda memakai {barang.nama}!")
                        else:
                            cetak_cepat(f"{barang.nama} tidak dipakai dan akan dibawa selama pertualanganmu.")
                    elif barang.jenis == "weapon":
                        cetak_cepat(f"\nAnda membeli {barang.nama}! 💸")
                        cetak_cepat(f"Apakah ingin langsung dipakai {barang.nama}? (iya/tidak):")
                        if input("> ").lower() == "iya":
                            pahlawan.senjata = barang
                            cetak_cepat(f"\nAnda memakai {barang.nama}!")
                        else:
                            cetak_cepat(f"{barang.nama} tidak dipakai dan akan dibawa selama pertualanganmu.")
                else:
                    cetak_lambat("\nUang Anda tidak cukup untuk membeli! ❌")
            else:
                cetak_lambat("\nInput tidak valid. ❌")
        except:
            cetak_lambat("\nInput tidak valid. ❌")

def elit(pahlawan):
    cetak_cepat("\n📦 Anda menemukan tiga peti misterius setelah mengalahkan musuh elit!")
    cetak_cepat("Peti ini terlihat seperti dilindungi oleh semacam sihir kuno.🔮")
    cetak_cepat("Anda hanya dapat membuka satu dari tiga peti yang tersedia!")
    cetak_cepat("Pilihlah peti misterius dengan bijak!")
    # Hanya armor dan weapon, tanpa potion
    peti_harta = []
    for barang in daftar_barang_toko[2:]:
        if barang.jenis != "potion":
            peti_harta.append(barang)
    peti_harta = random.sample(peti_harta, 3)
    nomor = 1
    for barang in peti_harta:
        print(f"{nomor}. 📦 Peti misterius #{nomor}")
        nomor += 1
    cetak_lambat("Pilih peti misterius yang ingin dibuka (1-3):")
    while True:
        try:
            nomor_peti = int(input("> ")) - 1
            if 0 <= nomor_peti < 3:
                barang = peti_harta[nomor_peti]
                cetak_cepat(f"\nAnda mendapatkan {barang.nama}!")
                # Tampilkan efek barang
                if barang.jenis == "armor":
                    print(f"Efek: +{barang.efek} pertahanan")
                elif barang.jenis == "weapon":
                    print(f"Efek: x{barang.efek} damage, tipe: {barang.jenis_senjata}")
                print(f"Apakah ingin langsung dipakai {barang.nama}? (iya/tidak)")
                jawaban = input("> ").lower()
                if jawaban == "iya":
                    if barang.jenis == "armor":
                        pahlawan.armor = barang
                        cetak_cepat(f"\nAnda memakai {barang.nama}!")
                    elif barang.jenis == "weapon":
                        if barang.jenis_senjata == pahlawan.jenis_senjata:
                            pahlawan.senjata = barang
                            cetak_cepat(f"\nAnda memakai {barang.nama}!")
                        else:
                            cetak_lambat("\nSenjata ini tidak cocok untuk kelas Anda!\n Anda terpaksa harus meninggalkan senjata ini di peti dan melanjutkan petualanganmu.")
                else:
                    cetak_cepat(f"{barang.nama} dibiarkan di peti dan Anda melanjutkan petualanganmu.")
                break
            else:
                cetak_lambat("\nInput tidak valid. ❌")
        except:
            cetak_lambat("\nInput tidak valid. ❌")

def mulai_permainan(): 
    cetak_lambat("Masukkan nama pahlawanmu:")
    nama = input("> ")
    cetak_lambat(f"\nSelamat datang {nama} di dunia Teks RPG!") 
    cetak_lambat("Sebelum memulai petualangan, Anda harus memilih kelas pahlawanmu.")
    cetak_lambat("Kelas pahlawan akan menentukan kemampuan dan gaya bertarungmu.")
    cetak_lambat("Setiap kelas memiliki kelebihan dan kekurangan masing-masing.")
    cetak_lambat("Pilihlah kelas pahlawanmu dengan bijak, karena ini akan mempengaruhi pertualanganmu di dunia ini.")
    
    cetak_lambat("\nTentukan kelas Anda:")
    print("1. Warrior 🗡️\n2. Mage 🧙 \n3. Tank 🛡️")
    print("--------------------------------")
    print("Deskripsi kelas:")
    print("Warrior: | Nyawa: 50 | Mana: 30 | Pertahanan: 1 | Senjata: Melee | cooldown: 2 giliran | mana cost: 15 |\nSkill: jika roll dadu hasilnya 1, 2, 3, 4, 5, 6 maka damage akan dikali sebesar x1.2, x1.4, x1.6, x1.8, x2.0, x3.0")
    print("--------------------------------")
    print("Mage: | Nyawa: 50 | Mana: 50 | Pertahanan: 1 | Senjata: Ranged | cooldown: 2 giliran | mana cost: 20 |\nSkill: jika roll dadu hasilnya [1 atau 2, damage: 5], [3 atau 4, : 7], [5, damage: 10], dan [6, damage: 20]")
    print("--------------------------------")
    print("Tank: | Nyawa: 75 | Mana: 30 | Pertahanan: 2 | Senjata: Melee | cooldown: 2 giliran | mana cost: 15 |\nSkill: jika roll dadu hasilnya ganjil, maka mendapatkan shield 5 atau jika genap maka tidak menerima damage sama sekali")
    print("--------------------------------")
    cetak_lambat("Pilih kelas yang Anda ingin mainkan (1-3 atau warrior/mage/tank):")
    while True:
        kelas = input("> ").lower()
        if kelas in ["1", "warrior"]:
            kelas_pahlawan = "Warrior"
            break
        elif kelas in ["2", "mage"]:
            kelas_pahlawan = "Mage"
            break
        elif kelas in ["3", "tank"]:
            kelas_pahlawan = "Tank"
            break
        else:
            print("\nInput tidak valid. ❌")
    pahlawan = Pahlawan(nama, kelas_pahlawan)
    
    cetak_lambat(f"\n{nama}, Anda ditugaskan untuk menakhlukkan musuh-musuh yang mengganggu di dunia ini.")
    cetak_lambat("Anda harus mengalahkan boss terakhir untuk menyelamatkan dunia ini dari kehancuran.")
    cetak_lambat("Selama pertualangan anda akan bertemu berbagai musuh.")
    cetak_lambat(f"{nama} sebagai {kelas_pahlawan}, pertualanganmu akan dimulai sekarang!")
    cetak_lambat("Semoga beruntung! 🍀")
    
    while True:
        pindah_pahlawan(pahlawan)
        posisi = pahlawan.posisi
        if lokasi_selesai.get(posisi):
            cetak_cepat("\nLokasi ini sudah bersih, tidak ada apa-apa di sini.")
            continue
        isi = PETA[posisi[0]][posisi[1]]
        if isi == "Awal":
            cetak_cepat("\nAnda berada di titik awal.")
        elif isi == "Musuh":
            if pertarungan(pahlawan, "biasa"):
                lokasi_selesai[posisi] = True
        elif isi == "Elit":
            if pertarungan(pahlawan, "elit"):
                lokasi_selesai[posisi] = True
                elit(pahlawan)
        elif isi == "Boss":
            if pertarungan(pahlawan, "boss"):
                cetak_lambat("🎉 Selamat! Anda telah mengalahkan boss dan menamatkan permainan! Anda berhasil! 🏆")
                cetak_lambat("TERIMA KASIH TELAH BERMAIN! 🙏, Sampai bertemu di lain waktu! 👋") 
                sys.exit()
        elif isi == "Toko":
            toko(pahlawan)
            lokasi_selesai[posisi] = True

def menu_panduan(): 
    print("-----------------------------------------")
    cetak_lambat("     📜📜📜 Panduan bermain 📜📜📜    ")
    print("-----------------------------------------")
    print("1. Ketik atas/bawah/kiri/kanan untuk bergerak")
    print("2. Kalahkan musuh Biasa/Elit untuk mendapatkan uang 5/10")
    print("3. Kalahkan musuh elit untuk mendapatkan peti misterius")
    print("4. Gunakan uang untuk membeli potion/armor/senjata di toko")
    print("5. Kalahkan boss untuk memenangkan permainan")
    print("6. Ketik input yang sesuai dengan perintah")
    print("0. Semoga beruntung dan selamat bermain!")
    print("------------------------------------------")
    print()
    menu_awal()

def menu_awal(): 
    print("-----------------------------------------")
    cetak_lambat("✨🌅 Selamat datang di dunia Text RPG 🌠")
    print("-----------------------------------------")
    cetak_cepat("            - 🎮 Main 🎮 -              ")
    cetak_cepat("           - 📜 Panduan 📜 -            ")
    cetak_cepat("            - 🏃 Keluar 🏃 -             ")
    cetak_cepat("             - Versi 1.0 -               ")
    print("-----------------------------------------")
    cetak_cepat("Silahkan ketik opsi: (Main/Panduan/Keluar)")
    while True:
        pilihan = input("> ").lower()
        print()
        if pilihan == "main":
            mulai_permainan()
            break
        elif pilihan == "panduan":
            menu_panduan()
            break
        elif pilihan == "keluar":
            cetak_lambat("TERIMA KASIH TELAH BERMAIN! 🙏, Sampai bertemu di lain waktu! 👋")
            sys.exit()
        else:
            cetak_lambat("Input tidak valid. ❌")

if __name__ == "__main__": # Sudah benar
    menu_awal()