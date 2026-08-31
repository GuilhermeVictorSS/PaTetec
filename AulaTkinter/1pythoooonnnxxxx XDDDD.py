import tkinter as tk

def calc_gasAlc():
    try:
        gas = float(entry_gas.get())
        alc = float(entry_alc.get())
        if alc >= 20:
            alc = (alc*2.90)-((alc*2.90)*0.05)
        else:
            alc = (alc*2.90)-((alc*2.90)*0.03)
        if gas >= 20:
            gas = (gas*3.30)-((gas*3.30)*0.06)
        else:
            gas = (gas*3.30)-((gas*3.30)*0.04)
        total = gas+alc
        lbl_result.config(text=f"O preço é: R${total:.2f}", fg="black")
    except ValueError:
        lbl_result.config(text="Erro: Digite números válidos!", fg="red")
        
def limpar():
    entry_alc.delete(0, tk.END)       # Apaga do início (0) até o fim (tk.END)
    entry_gas.delete(0, tk.END)     # Apaga do início (0) até o fim (tk.END)
    lbl_result.config(text="")      # Remove o texto do resultado

# Criar a janela principal
janela = tk.Tk()
janela.title("Calculadora de Gasosa")
janela.geometry("300x360") # Janela um pouco maior para acomodar o novo botão

# Alcool
lbl_alc = tk.Label(janela, text="Quantos litros de Alcool:", font=("Arial", 11))
lbl_alc.pack(pady=5)
entry_alc = tk.Entry(janela, font=("Arial", 11), justify="center")
entry_alc.pack(pady=5)

# Gasolina
lbl_gas = tk.Label(janela, text="Quantos liros de Gasolina:", font=("Arial", 11))
lbl_gas.pack(pady=5)
entry_gas = tk.Entry(janela, font=("Arial", 11), justify="center")
entry_gas.pack(pady=5)

# Botão de Calcular
botao_calcular = tk.Button(janela, text="Calcular Valor Total", command=calc_gasAlc, bg="#FFBB00", fg="black", font=("Arial", 11, "bold"))
botao_calcular.pack(pady=10)

# Novo Botão de Limpar
botao_limpar = tk.Button(janela, text="Limpar Campos", command=limpar, bg="#f44336", fg="white", font=("Arial", 11, "bold"))
botao_limpar.pack(pady=5)

# Rótulo para exibir o resultado
lbl_result = tk.Label(janela, text="", font=("Arial", 12, "bold"))
lbl_result.pack(pady=10)

# Iniciar aplicação
janela.mainloop()