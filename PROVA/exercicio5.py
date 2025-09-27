import tkinter as tk

janela = tk.Tk()

janela.title("Prova")
janela.geometry("700x150")

nome = "Daví Cavalcanti Lima"

label = tk.Label(janela, text=f"Agora eu, {nome}, dei um passo a mais na minha carreira de desenvolvedor!")
label.pack(padx=20, pady=20)

janela.mainloop()



