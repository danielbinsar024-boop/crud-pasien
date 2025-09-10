# data pasien menggunakan list of dictionary untuk bisa mengakses 
# data pasien secara rinci dengan menggunakan dictionary dan list untuk 
# mengakses data pasien satu per satu
pasien_rs_sehat = [
    {"id" : 111, "nama" : "Saroh", "penyakit" : "Demam", "obat" : "Paracetamol", "ruangan": 1},
    {"id" : 222, "nama" : "Eko", "penyakit" : "Panu", "obat" : "Miconazole", "ruangan": 2},
    {"id" : 333, "nama" : "Budi", "penyakit" : "Batuk", "obat" : "Siladex", "ruangan": 3},
    {"id" : 444, "nama" : "Rina", "penyakit" : "Gerd", "obat" : "Mylanta", "ruangan": 4},
    {"id" : 555, "nama" : "Nana", "penyakit" : "Alergi Kulit", "obat" : "Miconazole", "ruangan": 5}
    
]

#fungsi data pasien
def data_pasien():
    print(f"\n{"DATA PASIEN" :^40}\n")
    
    data = int(input("MASUKKAN ID : "))

    for i in pasien_rs_sehat:
        if data == i["id"]:
            print(f"ID : {i['id']}, NAMA : {i['nama']}, PENYAKIT : {i['penyakit']}, OBAT : {i['obat']}, RUANGAN : {i['ruangan']} ")
            return
    else:
        print("DATA PASIEN TIDAK ADA!")
            

#fungsi update data
def update_data():
    print(f"\n{"PERUBAHAN DATA PASIEN" :^40}\n")

    id_pasien = int(input("MASUKKAN ID :"))

    for i in pasien_rs_sehat:
        if id_pasien == i["id"]:
            print(f"DATA LAMA ->  ID : {i['id']}, NAMA : {i['nama']}, PENYAKIT : {i['penyakit']}, OBAT : {i['obat']}, RUANGAN : {i['ruangan']}")
            i["nama"] = input("MASUKKAN NAMA : ") or i["nama"]
            i["penyakit"] = input("MASUKKAN PENYAKIT : ") or i["penyakit"]
            i["obat"] = input("MASUKKAN OBAT : ") or i["obat"]
            i["ruangan"] = input("MASUKKAN NOMOR RUANGAN : ") or i["ruangan"]
            print("ANDA BERHASIL MERUBAH DATA PASIEN")
            return
    else:
        print("PASIEN TIDAK DITEMUKAN!")



#fungsi tambah data
def tambah_data():
    print(f"\n{"TAMBAH DATA PASIEN" :^40}\n")
    
    id_pb = (len(pasien_rs_sehat) + 1) * 111
    nama_pb = input("MASUKKAN NAMA BARU : ")
    penyakit_pb = input("MASUKKAN NAMA PENYAKIT : ")
    obat_pb = input("MASUKKAN NAMA OBAT : ")
    ruangan_pb = int(input("MASUKKAN NOMOR RUANGAN : "))

    pasien_rs_sehat.append({"id" : id_pb, "nama" : nama_pb, "penyakit" : penyakit_pb, "obat" : obat_pb, "ruangan": ruangan_pb})
    print("SELAMAT DATANG PASIEN BARU ! LEKAS SEMBUH.")

    

#fungsi hapus data
def hapus_data():
    print(f"\n{"HAPUS DATA PASIEN" :^40}\n")
    hapus_id = int(input("MASUKKAN ID PASIEN : "))

    for i in pasien_rs_sehat:
        if i["id"] == hapus_id:
            pasien_rs_sehat.remove(i)
            print("DATA PASIEN BERHASIL DIHAPUS. SEHAT SELALU.")
            return
    else:
        print("ID PASIEN TIDAK VALID!")


    
#menu utama 
while True :
    print(f"\n{"MENU UTAMA" :^40}\n")
    print(f"1. DATA PASIEN")
    print(f"2. UPDATE DATA ")
    print(f"3. TAMBAH DATA")
    print(f"4. HAPUS DATA")
    print(f"5. KELUAR")
    

    inputUser = input("\nPILIHAN : ")
    if inputUser == "1":
        data_pasien()
    elif inputUser == "2":
        update_data()
    elif inputUser == "3":
        tambah_data()
    elif inputUser == "4":
        hapus_data()
    elif inputUser == "5":
        print("PROGRAM SELESAI.")
        break
    else:
        print("ANDA TIDAK SERIUS.")
        