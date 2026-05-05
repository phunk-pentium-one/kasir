import tkinter as tk
from tkinter import messagebox

def hitung_transaksi():
    try:
        # Ambil data dari input
        nama_barang = entry_barang.get()
        harga = float(entry_harga.get())
        jumlah = int(entry_jumlah.get())
        uang_bayar = float(entry_bayar.get())

        # Logika hitung
        total_harga = harga * jumlah
        kembalian = uang_bayar - total_harga

        if kembalian < 0:
            messagebox.showerror("Error", "Uang Anda tidak cukup!")
        else:
            # Tampilkan hasil di area Struk
            teks_struk = (
                f"--- STRUK PEMBAYARAN ---\n"
                f"Barang: {nama_barang}\n"
                f"Total: Rp {total_harga:,.0f}\n"
                f"Bayar: Rp {uang_bayar:,.0f}\n"
                f"Kembalian: Rp {kembalian:,.0f}\n"
                f"------------------------"
            )
            label_hasil.config(text=teks_struk, fg="green")
            
    except ValueError:
        messagebox.showwarning("Input Salah", "Harap masukkan angka yang valid!")

# 1. Inisialisasi Window
root = tk.Tk()
root.title("Aplikasi Kasir Toko")
root.geometry("400x500")

# 2. Komponen UI (Label & Entry)
tk.Label(root, text="SISTEM KASIR SEDERHANA", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Nama Barang:").pack()
entry_barang = tk.Entry(root)
entry_barang.pack()

tk.Label(root, text="Harga Satuan (Rp):").pack()
entry_harga = tk.Entry(root)
entry_harga.pack()

tk.Label(root, text="Jumlah Beli:").pack()
entry_jumlah = tk.Entry(root)
entry_jumlah.pack()

tk.Label(root, text="Uang Bayar (Rp):").pack()
entry_bayar = tk.Entry(root)
entry_bayar.pack()

# 3. Tombol Hitung
btn_hitung = tk.Button(root, text="PROSES TRANSAKSI", command=hitung_transaksi, bg="blue", fg="white", font=("Arial", 10, "bold"))
btn_hitung.pack(pady=20)

# 4. Area Tampilan Struk
label_hasil = tk.Label(root, text="", font=("Courier", 10), justify="left")
label_hasil.pack(pady=10)

# Jalankan Aplikasi
root.mainloop()
