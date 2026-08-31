import tkinter as tk

def calc():
    try:
        m1 = float(entry_m1.get())
        m2 = float(entry_m2.get())
        w1 = float(entry_w1.get())
        w2 = float(entry_w2.get())
        if m1 > m2:
            oldM = m1
            newM = m2
        else:
            oldM = m2
            newM = m1
        if w1 > w2:
            oldW = w1
            newW = w2
        else:
            oldW = w2
            newW = w1
        mw1 = oldM*newW
        mw2 = oldW*newM
        lbl_result.config(text=f"Homem+velho x Mulher+nova {mw1} \n Homem+novo x Mulher+velha {mw2}", fg="black")
    except ValueError:
        lbl_result.config(text="Erro: Digite números válidos!", fg="red")
        
def limpar():
    entry_m1.delete(0, tk.END)   
    entry_m2.delete(0, tk.END)
    entry_w1.delete(0, tk.END)      
    entry_w2.delete(0, tk.END)
    lbl_result.config(text="")    

# Criar a janela principal
janela = tk.Tk()
janela.title("Homem+velho x Mulher+nova \n Mulher+velha x Homem+novo")
janela.geometry("500x560") # Janela maior para acomodar todos os campos

# Homens
lbl_m1 = tk.Label(janela, text="Idade do Homem 1", font=("Arial", 11))
lbl_m1.pack(pady=5)
entry_m1 = tk.Entry(janela, font=("Arial", 11), justify="center")
entry_m1.pack(pady=5)

lbl_m2 = tk.Label(janela, text="Idade do Homem 2", font=("Arial", 11))
lbl_m2.pack(pady=5)
entry_m2 = tk.Entry(janela, font=("Arial", 11), justify="center")
entry_m2.pack(pady=5)

# Mulheres
lbl_w1 = tk.Label(janela, text="Idade da Mulher 1", font=("Arial", 11))
lbl_w1.pack(pady=5)
entry_w1 = tk.Entry(janela, font=("Arial", 11), justify="center")
entry_w1.pack(pady=5)

lbl_w2 = tk.Label(janela, text="Idade da Mulher 2", font=("Arial", 11))
lbl_w2.pack(pady=5)
entry_w2 = tk.Entry(janela, font=("Arial", 11), justify="center")
entry_w2.pack(pady=5)

# Botão de Calcular
botao_calcular = tk.Button(janela, text="Calcule", command=calc,bg="#00FF95", fg="black", font=("Arial", 11, "bold"))
botao_calcular.pack(pady=10)

# Novo Botão de Limpar
botao_limpar = tk.Button(janela, text="Limpar Campos", command=limpar, bg="#f44336", fg="white", font=("Arial", 11, "bold"))
botao_limpar.pack(pady=5)

# Rótulo para exibir o resultado
lbl_result = tk.Label(janela, text="", font=("Arial", 12, "bold"))
lbl_result.pack(pady=10)

# Iniciar aplicação
janela.mainloop()