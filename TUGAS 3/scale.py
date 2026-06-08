import tkinter as tk
root = tk.Tk()
root.title("Scale")
root.geometry("300x180")
root.configure(bg="pink")


def update_nilai(val):    # Menampilkan nilai Scale secara lansung saat slider digeser 
    label_nilai.config(text=f"Nilai saat ini: {val}")

tk.Label(root,bg="pink",fg="maroon", text="atur usia kamu:", font=("Arial", 15, "bold")).pack(pady=10)

# rentang nilai dari 0 - 100
skala = tk.Scale(root,length=200,bg="white", from_=0, to=100, orient=tk.HORIZONTAL, command=update_nilai) 
skala.pack(pady=15)

# nilai yang dipilih
label_nilai = tk.Label(root,bg="white",fg="red", text="usia saat ini: 0", font=("Arial", 12))
label_nilai.pack(pady=10)

root.mainloop()