import tkinter as tk
from tkinter import messagebox

#aplicação em nova tela

tela = tk.Tk()
tela.title('GTA VII Download rápido.mediafire')
tela.geometry('800x600')

#botão de ação

def on_bt_click():
    messagebox.showinfo('Download em andamento','Seu arquivo(vírus.aniquilador/de/pc-entrou-no_seu_pc) está sendo baixado')

#widgets
button = tk.Button(tela, text='Download', command=on_bt_click, bg='lightblue')
label = tk.Label(tela, text='GTA 7, dowload rápido e fácil, 100% seguro e traquilo, zero vírus e anti-malware, baixe grátis agora!!!', font=('Arial', 24))


#posição dos botões
label.pack(pady=67)
button.pack(pady=42)

tela.mainloop()