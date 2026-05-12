from tkinter import font

import tkinter as tk

root= tk.Tk()
root.title("Simulador de Investimentos - Sicredi")
root.geometry("400x420")
root.configure(bg="grey")
root.resizable(width=False, height=False)

# Título
tk.Label(root,text="=== Investimentos ===", font = ("Arial", 14, "bold"), bg="#005c36", fg="yellow").pack(pady=(24, 4))

tklabel = tk.Label(root,
                   text="Sicredi",
                   font = ("Arial", 10, "italic"),
                   bg="#005c36", fg="#a8d5bc"
                   ).pack(pady=(0, 20))

# Valor Inicial
tk.Label(root,
         text="Valor inicial (R$):",
         font = ("Arial", 10, "bold"),
         bg="#005c36", fg="white"
         ).pack(anchor = "w")

entrada_principal(root,
                  font = ("Arial", 12),
                  bg="#fff", fg="#005c36",
                  relief="groove", width=20,
                  ).pack(pady=(0, 0))

root.mainloop()