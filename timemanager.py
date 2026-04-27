import tkinter as tk
from tkinter import messagebox


def pievienot_uzdevumu():
    uzdevums = ievades_lauks.get()
    
    if uzdevums == "":
        messagebox.showwarning("Kļūda", "Uzdevums nevar būt tukšs!")
        return
    
    saraksts.insert(tk.END, "❌ " + uzdevums)
    ievades_lauks.delete(0, tk.END)


def dzest_uzdevumu():
    try:
        izvelets = saraksts.curselection()
        saraksts.delete(izvelets)
    except:
        messagebox.showwarning("Kļūda", "Izvēlies uzdevumu!")


def atzimet_izpilditu():
    try:
        index = saraksts.curselection()[0]
        teksts = saraksts.get(index)
        
        if teksts.startswith("✔"):
            return
        
        saraksts.delete(index)
        saraksts.insert(index, "✔ " + teksts[2:])
    except:
        messagebox.showwarning("Kļūda", "Izvēlies uzdevumu!")



logs = tk.Tk()
logs.title("Uzdevumu saraksts")
logs.geometry("400x350")

ievades_lauks = tk.Entry(logs, width=30)
ievades_lauks.pack(pady=10)

tk.Button(logs, text="Pievienot", command=pievienot_uzdevumu).pack()
tk.Button(logs, text="Atzīmēt kā izpildītu", command=atzimet_izpilditu).pack()
tk.Button(logs, text="Dzēst", command=dzest_uzdevumu).pack()

saraksts = tk.Listbox(logs, width=40, height=10)
saraksts.pack(pady=10)

logs.mainloop()