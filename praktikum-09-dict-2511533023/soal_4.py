# Membaca input dan memecahnya menjadi list
all_students = input("Masukkan angka: ").split()
submissions = input("Masukkan angka: ").split()

# Menggunakan set untuk membuang nomor ganda dan mencari selisih
submitted_set = set(submissions)
not_submitted_set = set(all_students) - submitted_set

# Menampilkan jumlah yang sudah dan belum mengumpulkan
print(f"Submitted: {len(submitted_set)} students")
print(f"Not submitted: {len(not_submitted_set)} students")

# Menelusuri daftar kelas dari depan agar urutan tetap sesuai
for student in all_students:
    if student not in submitted_set:
        print(student)