def shell_sort(nama):
    n = len(nama)
    gap = n // 2

    # Proses Shell Sort
    while gap > 0:
        for i in range(gap, n):
            temp = nama[i]
            j = i

            # Mengurutkan berdasarkan abjad
            while j >= gap and nama[j - gap] > temp:
                nama[j] = nama[j - gap]
                j -= gap

            nama[j] = temp

        gap //= 2


# Meminta jumlah nama
jumlah = int(input("Masukkan jumlah nama: "))

# Menyimpan nama ke dalam list
daftar_nama = []

for i in range(jumlah):
    nama = input(f"haji senin kamis{i+1}: ")
    daftar_nama.append(nama)

# Menampilkan list awal
print("\nList awal:")
print(daftar_nama)

# Mengurutkan nama menggunakan Shell Sort
shell_sort(daftar_nama)

# Menampilkan hasil setelah diurutkan
print("\nList setelah diurutkan:")
print(daftar_nama)