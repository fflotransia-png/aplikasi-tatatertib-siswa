import tkinter as tk

root = tk.Tk()
root.title("Contoh Menu")
root.geometry("500x320")

def file_baru():
    print("Perintah File Baru dijalankan")

menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="File Baru", command=file_baru)
file_menu.add_command(label="Buka")
file_menu.add_separator()
file_menu.add_command(label="Keluar", command=root.quit)
menu_bar.add_cascade(label="File", menu=file_menu)
root.config(menu=menu_bar)

root.mainloop()
