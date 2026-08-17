import tkinter as tk
from tkinter import messagebox

def calcular_imc():
    try:
        #substituir vírgula por ponto
        peso = float(entrar_peso.get().replace(",","."))
        altura = float(entrar_altura.get().replace(",","."))

        #converter a altura em centímetros(1.75para 175)
        if altura>3:
            altura /=100
        if peso <= 0 or altura <=0:
            messagebox.showerror("Erro","Peso e altura não pode se ZERO")

            return
        imc = peso/(altura**2)
        if imc < 18.5:
            classificacao = "Abaixo do peso"
            cor = "#00FFFF"
        elif 18.5<= imc < 25:
            classificacao ="peso comum"
            cor = "#00FA9A"
        else:
            classificacao ="Você é uma bola humana, próximo a um buraco negro"
            cor = "#EE0000"
        
        #tarefa
        
        kgm_resultado.config (text=f"IMC: {imc:.2f}\n{classificacao}",fg = cor)

    except ValueError:
            messagebox.showerror(
                "Erro de entrada",
                "Insira valoras numéricos válidos"
                )
#janela alfa
janela = tk.Tk()
janela.title("Você é gordo? vamos descobrir")
janela.geometry("660x480")
janela.resizable(False,False)

#Título
kgm_titulo = tk.Label(
janela, text="Qual o nível da sua gordura(mental)?",font=("Arial",16,"bold")
)
kgm_titulo.pack(pady=12)

#corpo peso
frame_peso = tk.Frame(janela)
frame_peso.pack(pady=5)
kgm_peso = tk.Label(
    frame_peso, text="Gordura(mental(kg)): ",font=("Arial",12),
    width=30, anchor="e"
)
kgm_peso.pack(side=tk.LEFT)
entrar_peso = tk.Entry(frame_peso, font=("Arial"), width= 12)
entrar_peso.pack(side=tk.LEFT, padx=5)

#corpo altura
frame_altura = tk.Frame(janela)
frame_altura.pack(pady=5)
kgm_altura = tk.Label(
    frame_altura, text="Altura(espiritual(m)): ",font=("Arial",12),
    width=30, anchor="e"
)
kgm_altura.pack(side=tk.LEFT)
entrar_altura = tk.Entry(frame_altura, font=("Arial"), width= 12)
entrar_altura.pack(side=tk.LEFT, padx=5)



janela.mainloop()