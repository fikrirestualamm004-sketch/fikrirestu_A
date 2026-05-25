def bubble_sort_nama(nama_peserta):
    n = len(nama_peserta)

    for i in range(n - 1):
        for j in range(n - i - 1):

            # Membandingkan nama berdasarkan abjad
            if nama_peserta[j] > nama_peserta[j + 1]:

                # Menukar posisi
                nama_peserta[j], nama_peserta[j + 1] = (
                    nama_peserta[j + 1],
                    nama_peserta[j]
                )

    return nama_peserta


# Daftar nama peserta
peserta = ["aji", "inay", "fikri", "dewa", "aal"]

print("Sebelum diurutkan:")
print(peserta)

bubble_sort_nama(peserta)

print("\nSetelah diurutkan:")
print(peserta)