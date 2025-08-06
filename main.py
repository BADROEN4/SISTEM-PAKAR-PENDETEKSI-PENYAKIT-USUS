import os

def clear_screen():
    """Untuk Membersihkan Script Dari Tampilan."""
    os.system('cls' if os.name == 'nt' else 'clear')

def get_user_input(prompt, valid_options):
    """Memvalidasi User Saat Menginput Pada Form Opsi."""
    while True:
        user_input = input(prompt).lower()
        if user_input in valid_options:
            return user_input
        else:
            print(f"Pilihan tidak valid. Silakan masukkan salah satu dari: {', '.join(valid_options)}")

def main():
    """Fungsi Utama untuk Menjalankan Program Diagnosa Infeksi Gastrointestinal."""
    clear_screen()
    print("+-----------------------------------------------+")
    print("|\t Selamat Datang di Program Saya \t|")
    print("+-----------------------------------------------+")
    print("|\t Pendeteksi INFEKSI GASTRO USUS \t|")
    print("+-----------------------------------------------+")
    print("|\t TUGAS UTS KECERDASAN BUATAN SA \t|")
    print("+-----------------------------------------------+")

    print("+-----------------------------------------------+")
    print("|\t FARHAN BADRU TAMAM | A11.2020.12992 \t|")
    print("+-----------------------------------------------+")

    nama = input("Masukkan nama Anda: ")
    while True:
        umur_str = input("Masukkan umur Anda: ")
        if umur_str.isdigit():
            umur = int(umur_str)
            break
        else:
            print("Umur harus berupa angka. Silakan coba lagi.")

    clear_screen()
    print(f"Halo, {nama}! Anda berumur {umur} tahun.")
    pilihan = get_user_input("Apakah Anda ingin melakukan diagnosa? (y/n): ", ['y', 'n'])

    if pilihan == 'y':
        gejala = {
            1: "Sering Mengalami Buang Air Besar",
            2: "Mengalami Berak Encer",
            3: "Mengalami Berak Berdarah",
            4: "Mengalami Lesu dan Tidak Bergairah",
            5: "Tidak Selera Makan",
            6: "Mengalami Pusing",
            7: "Mengalami Pingsan",
            8: "Mengalami Suhu Tubuh Tinggi",
            9: "Mengalami Tekanan Darah Rendah",
            10: "Mengalami Nyeri Perut",
            11: "Mengalami Mual dan Muntah"
        }

        print("\nApakah Anda mengalami gejala berikut ini?")
        for num, desc in gejala.items():
            print(f"{num}. {desc}")

        diagnosa1 = get_user_input("Apakah Anda mengalami salah satu gejala di atas? (y/n): ", ['y', 'n'])

        if diagnosa1 == 'y':
            print("\nAnda mungkin mengalami infeksi gastrointestinal. Sebaiknya segera periksakan diri ke dokter.")
        if diagnosa1 == 'n':
            print("\nAnda tidak mengalami gejala yang mengarah ke infeksi gastrointestinal. Namun, jika Anda merasa tidak enak badan, tetap disarankan untuk berkonsultasi dengan profesional medis.")

            print("+-------------------------------------------------------------------+")
            print("|\t Terima kasih telah menggunakan program ini. Sampai jumpa! \t\t|")
            print("+-------------------------------------------------------------------+")

if __name__ == "__main__":
    main()