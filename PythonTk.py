#By Gabriel
import tkinter as tk
from tkinter import messagebox

def calcular_idade():
    try:
        idade = int(entry_idade.get())
        falta = 18 - idade

        if idade <= 0:
            messagebox.showerror(
                "ERRO!","Idade não pode ser menor ou igual a zero."
            )
            return
        
        if idade < 16:
            classificacao = f"Você não pode votar!\n Faltam {falta} anos até que você possa votar."
            cor="#00c3ff"

        elif 16 >= idade <= 18:
            classificacao="Você pode votar antecipadamente! "
            cor="#20fa03"

        else: 
            classificacao="Você pode votar!"
            cor="#ff0000"

        lbl_resultado.config( 
            text=f"Resultado:\n{classificacao}", fg=cor
        )

    except ValueError:
        messagebox.showerror(
            "Erro de entrada",
            "Faz isso direito"
        )
#janela principal
janela=tk.Tk()
janela.title("Urna que vê se você pode votar")
janela.geometry("320x280")
janela.resizable()

#Titulo
lbl_titulo = tk.Label(
janela, text="Urna que vê se você pode votar", font=("Arial", 14, "bold")
)
lbl_titulo.pack(pady=12)

#campo PESO
frame_idade = tk.Frame(janela)
frame_idade.pack(pady=5)
lbl_idade = tk.Label(
    frame_idade,text="Idade: ", font=("Arial",10), width=10, anchor="e"
)
lbl_idade.pack(side=tk.LEFT)
entry_idade = tk.Entry(frame_idade,font=("Arial",10), width= 12)
entry_idade.pack(side=tk.LEFT, padx=5)


# BOTÃO
btn_calcular = tk.Button(
    janela,
    text="Calcular",
    font=("Arial", 10, "bold"),
    command=calcular_idade
)
btn_calcular.pack(pady=15)

# RESULTADO
lbl_resultado = tk.Label(
    janela,
    text="",
    font=("Arial", 11, "bold")
)
lbl_resultado.pack(pady=5)


janela.mainloop()


