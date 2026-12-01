# def situacao(nota):
#     if nota >= 7:
#         return "Aprovado"
#     elif nota >= 5:
#         return "Recuperação"
#     else:
#         return "Reprovado"
    
# # print(situacao(8.5))
# # print(situacao(6.0))
# # print(situacao(3.0))

# nome = (input("Digite seu nome: "))

# nota = (input("DIgite sua primeira nota: "))
# print(f"Olá {nome}! Sua nota foi: {nota}")
# print(situacao(nota))

import tkinter as tk
import random

MAX_POPUPS = 1500
DURACAO = 30000  

popups = []
encerrado = False

mensagens = [
    "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",
     "ERRO CRÍTICO",
    "SISTEMA EM ALERTA",
    "ANOMALIA DETECTADA",
    "FALHA DE SEGURANÇA",
    "VERIFICANDO SISTEMA...",
    "OPERAÇÃO FALHOU!",
    "ALERTA DO SISTEMA",

    
]

root = tk.Tk()
root.withdraw()

def fechar_tudo(event=None):
    global encerrado

    if encerrado:
        return

    encerrado = True

    for janela in popups[:]:
        try:
            janela.destroy()
        except tk.TclError:
            pass

    popups.clear()
    root.destroy()

root.bind_all("<Control-Shift-q>", fechar_tudo)

def criar_popup():
    if encerrado or len(popups) >= MAX_POPUPS:
        return

    janela = tk.Toplevel(root)
    janela.title(random.choice(mensagens))
    janela.configure(bg="#240000")

    largura = 340
    altura = 180

    x = random.randint(
        0,
        max(0, janela.winfo_screenwidth() - largura)
    )

    y = random.randint(
        0,
        max(0, janela.winfo_screenheight() - altura)
    )

    janela.geometry(f"{largura}x{altura}+{x}+{y}")

    popups.append(janela)

    tk.Label(
        janela,
        text="⚠ ALERTA ⚠",
        bg="#240000",
        fg="#ff0000",
        font=("Arial", 22, "bold")
    ).pack(pady=12)

    tk.Label(
        janela,
        text=random.choice([
            "Atividade suspeita detectada!",
            "Falha de sistema simulada!",
            "Anomalia visual encontrada!",
            "Verificação fictícia em andamento!"
        ]),
        bg="#240000",
        fg="white",
        font=("Arial", 11)
    ).pack(pady=8)

    tk.Label(
        janela,
        text="SIMULAÇÃO",
        bg="#240000",
        fg="#00ff00",
        font=("Arial", 10, "bold")
    ).pack()

    tk.Button(
        janela,
        text="FECHAR",
        bg="#aa0000",
        fg="white",
        command=janela.destroy
    ).pack(pady=10)

    janela.protocol(
        "WM_DELETE_WINDOW",
        janela.destroy
    )

    janela.bind(
        "<Destroy>",
        lambda e: popups.remove(janela)
        if janela in popups else None
    )

def iniciar():
    for i in range(MAX_POPUPS):
        root.after(i * 1, criar_popup)

    root.after(DURACAO, fechar_tudo)

# Atalho de emergência
root.bind_all("<Control-Shift-q>", fechar_tudo)

# Início automático
iniciar()

root.mainloop()


