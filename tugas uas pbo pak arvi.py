import datetime
import tkinter as tk
from tkinter import messagebox, simpledialog, filedialog

class Item:
    def __init__(self, nama, harga, jumlah):
        if not nama.strip():
            raise ValueError("Nama item tidak boleh kosong.")
        if harga <= 0:
            raise ValueError("Harga harus lebih dari 0.")
        if jumlah <= 0:
            raise ValueError("Jumlah harus lebih dari 0.")
        self.nama = nama
        self.harga = harga
        self.jumlah = jumlah

    def total_harga(self):
        return self.harga * self.jumlah

    def __str__(self):
        return f"{self.nama} - {self.jumlah} x Rp{self.harga} = Rp{self.total_harga()}"

class Transaksi:
    def __init__(self):
        self.items = []
        self.waktu = datetime.datetime.now()

    def tambah_item(self, item):
        self.items.append(item)

    def hapus_item(self, nama):
        for item in self.items:
            if item.nama.lower() == nama.lower():
                self.items.remove(item)
                return True
        return False

    def edit_item(self, nama, harga_baru=None, jumlah_baru=None):
        for item in self.items:
            if item.nama.lower() == nama.lower():
                if harga_baru is not None:
                    if harga_baru <= 0:
                        raise ValueError("Harga baru harus lebih dari 0.")
                    item.harga = harga_baru
                if jumlah_baru is not None:
                    if jumlah_baru <= 0:
                        raise ValueError("Jumlah baru harus lebih dari 0.")
                    item.jumlah = jumlah_baru
                return True
        return False

    def total_belanja(self):
        return sum(item.total_harga() for item in self.items)

    def get_struk_text(self):
        text = "=== STRUK BELANJA ===\n"
        text += f"Waktu: {self.waktu.strftime('%Y-%m-%d %H:%M:%S')}\n"
        if not self.items:
            text += "Tidak ada item dalam transaksi.\n"
            return text
        for item in self.items:
            text += str(item) + "\n"
        text += f"Total: Rp{self.total_belanja()}\n"
        return text

    def simpan_struk_ke_file(self, filename="struk.txt"):
        with open(filename, "w") as f:
            f.write(self.get_struk_text())
        return filename

class Kasir:
    def __init__(self, root):
        self.transaksi = Transaksi()
        self.root = root
        self.root.title("Kasir Sederhana")
        self.root.geometry("600x500")
        self.root.configure(bg="#E8F4FD")  # Light blue background

        # Frame untuk input item
        self.frame_input = tk.Frame(root, bg="#B3D9FF", bd=2, relief="groove")  # Light blue frame
        self.frame_input.pack(pady=10, padx=10, fill="x")

        tk.Label(self.frame_input, text="Nama Item:", bg="#B3D9FF", fg="#1E3A5F", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", pady=2)
        self.entry_nama = tk.Entry(self.frame_input, bg="#FFFFFF", fg="#000000")
        self.entry_nama.grid(row=0, column=1, pady=2, padx=5, sticky="ew")

        tk.Label(self.frame_input, text="Harga:", bg="#B3D9FF", fg="#1E3A5F", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="w", pady=2)
        self.entry_harga = tk.Entry(self.frame_input, bg="#FFFFFF", fg="#000000")
        self.entry_harga.grid(row=1, column=1, pady=2, padx=5, sticky="ew")

        tk.Label(self.frame_input, text="Jumlah:", bg="#B3D9FF", fg="#1E3A5F", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky="w", pady=2)
        self.entry_jumlah = tk.Entry(self.frame_input, bg="#FFFFFF", fg="#000000")
        self.entry_jumlah.grid(row=2, column=1, pady=2, padx=5, sticky="ew")

        tk.Button(self.frame_input, text="Tambah Item", command=self.tambah_item, bg="#4CAF50", fg="#FFFFFF", font=("Arial", 10, "bold")).grid(row=3, column=0, columnspan=2, pady=5)

        # Frame untuk daftar item
        self.frame_list = tk.Frame(root, bg="#D1ECF1", bd=2, relief="groove")  # Light cyan frame
        self.frame_list.pack(pady=10, padx=10, fill="both", expand=True)

        tk.Label(self.frame_list, text="Daftar Item:", bg="#D1ECF1", fg="#0C5460", font=("Arial", 12, "bold")).pack(pady=5)
        self.listbox_items = tk.Listbox(self.frame_list, width=50, height=10, bg="#FFFFFF", fg="#000000", selectbackground="#B3D9FF")
        self.listbox_items.pack(padx=5, pady=5, fill="both", expand=True)

        # Frame untuk total dan aksi
        self.frame_total = tk.Frame(root, bg="#FFF3CD", bd=2, relief="groove")  # Light yellow frame
        self.frame_total.pack(pady=10, padx=10, fill="x")

        self.label_total = tk.Label(self.frame_total, text="Total: Rp0", bg="#FFF3CD", fg="#856404", font=("Arial", 12, "bold"))
        self.label_total.pack(pady=5)

        button_style = {"bg": "#007BFF", "fg": "#FFFFFF", "font": ("Arial", 9, "bold"), "padx": 5, "pady": 2}
        tk.Button(self.frame_total, text="Hapus Item", command=self.hapus_item, **button_style).pack(side=tk.LEFT, padx=2)
        tk.Button(self.frame_total, text="Edit Item", command=self.edit_item, **button_style).pack(side=tk.LEFT, padx=2)
        tk.Button(self.frame_total, text="Bayar", command=self.bayar, bg="#28A745", **{k: v for k, v in button_style.items() if k != "bg"}).pack(side=tk.LEFT, padx=2)
        tk.Button(self.frame_total, text="Simpan Struk", command=self.simpan_struk, **button_style).pack(side=tk.LEFT, padx=2)
        tk.Button(self.frame_total, text="Keluar", command=root.quit, bg="#DC3545", **{k: v for k, v in button_style.items() if k != "bg"}).pack(side=tk.LEFT, padx=2)

    def tambah_item(self):
        try:
            nama = self.entry_nama.get()
            harga = float(self.entry_harga.get())
            jumlah = int(self.entry_jumlah.get())
            item = Item(nama, harga, jumlah)
            self.transaksi.tambah_item(item)
            self.update_listbox()
            self.update_total()
            self.clear_entries()
            messagebox.showinfo("Sukses", "Item ditambahkan!")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def update_listbox(self):
        self.listbox_items.delete(0, tk.END)
        for item in self.transaksi.items:
            self.listbox_items.insert(tk.END, str(item))

    def update_total(self):
        total = self.transaksi.total_belanja()
        self.label_total.config(text=f"Total: Rp{total}")

    def clear_entries(self):
        self.entry_nama.delete(0, tk.END)
        self.entry_harga.delete(0, tk.END)
        self.entry_jumlah.delete(0, tk.END)

    def hapus_item(self):
        selected = self.listbox_items.curselection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih item yang ingin dihapus.")
            return
        nama = self.transaksi.items[selected[0]].nama
        if self.transaksi.hapus_item(nama):
            self.update_listbox()
            self.update_total()
            messagebox.showinfo("Sukses", "Item dihapus!")
        else:
            messagebox.showerror("Error", "Item tidak ditemukan.")

    def edit_item(self):
        selected = self.listbox_items.curselection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih item yang ingin diedit.")
            return
        item = self.transaksi.items[selected[0]]
        new_harga = simpledialog.askfloat("Edit Harga", f"Harga baru untuk {item.nama}:", initialvalue=item.harga)
        new_jumlah = simpledialog.askinteger("Edit Jumlah", f"Jumlah baru untuk {item.nama}:", initialvalue=item.jumlah)
        try:
            if self.transaksi.edit_item(item.nama, new_harga, new_jumlah):
                self.update_listbox()
                self.update_total()
                messagebox.showinfo("Sukses", "Item diedit!")
            else:
                messagebox.showerror("Error", "Item tidak ditemukan.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def bayar(self):
        total = self.transaksi.total_belanja()
        if total == 0:
            messagebox.showwarning("Peringatan", "Tidak ada item untuk dibayar.")
            return
        bayar = simpledialog.askfloat("Bayar", f"Total: Rp{total}\nJumlah bayar:")
        if bayar is None:
            return
        if bayar >= total:
            kembalian = bayar - total
            messagebox.showinfo("Pembayaran Berhasil", f"Kembalian: Rp{kembalian}\nTerima kasih!")
            self.transaksi.simpan_struk_ke_file()
            self.transaksi = Transaksi()
            self.update_listbox()
            self.update_total()
        else:
            messagebox.showerror("Error", "Uang tidak cukup!")

    def simpan_struk(self):
        filename = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if filename:
            self.transaksi.simpan_struk_ke_file(filename)
            messagebox.showinfo("Sukses", f"Struk disimpan ke {filename}")

if __name__ == "__main__":
    root = tk.Tk()
    kasir = Kasir(root)
    root.mainloop()
