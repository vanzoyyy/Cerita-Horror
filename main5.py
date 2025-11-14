# nested = bersarang
# di dalam if / elif / else ada conditional

# CERITA HORROR

print("Kamu sedang berjalan di malam hari yang gelap gulita...")
print("Tiba-tiba kamu mendengar suara aneh dari balik semak-semak.")
print("Apa yang akan kamu lakukan?")
print("1. Mendekati suara tersebut")
print("2. Berlari menjauh secepat mungkin")
choice = int(input("Masukkan pilihanmu (1 atau 2): "))
if choice == 1:
    print("Kamu memutuskan untuk mendekati suara tersebut...")
    print("Ternyata suara itu berasal dari seekor kucing liar yang sedang mencari makan.")
    print("Kamu merasa lega dan melanjutkan perjalananmu.")
elif choice == 2:
    print("Kamu berlari menjauh secepat mungkin...")
    print("Namun, kamu tersandung sebuah batu dan jatuh.")
    print("Saat kamu bangun, kamu melihat sosok misterius di dekatmu.")
    print("Apa yang akan kamu lakukan?")
    print("1. Bertanya siapa dia")
    print("2. Berteriak minta tolong")
    sub_choice = int(input("Masukkan pilihanmu (1 atau 2): "))
    if sub_choice == 1:
        print("Kamu bertanya siapa dia...")
        print("Sosok itu ternyata adalah seorang penyihir baik hati yang sedang berlatih sihir di hutan.")
        print("Dia membantumu berdiri dan mengantarmu pulang.")
    elif sub_choice == 2:
        print("Kamu berteriak minta tolong...")
        print("Ternyata teriakanmu menarik perhatian beberapa penduduk desa yang sedang berpatroli.")
        print("Mereka datang membantumu dan mengusir sosok misterius itu pergi.")
