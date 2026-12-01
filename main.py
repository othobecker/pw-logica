import glob
import os
import platform
import random
import subprocess
import webbrowser
import tkinter as tk

# ----------------- CONFIGURAÇÃO -----------------
DESLIGAR_DE_VERDADE = True   # True = desliga o PC na hora, sem aviso (salve tudo antes!)
PASTA_MEMES = "memes"        # opcional: coloque imagens .png/.gif aqui e elas entram nos popups
VIDEO_URL = "https://www.youtube.com/watch?v=SWDaqZDNbsM&list=RDSWDaqZDNbsM&start_radio=1"
# -------------------------------------------------

VIRUS = [
    ("ALERTA DE VÍRUS", "Trojan.Win32.Banana detectado!"),
    ("ERRO CRÍTICO", "Seus arquivos estão sendo criptografados..."),
    ("INFECÇÃO", "47 vírus encontrados no seu computador!"),
    ("SUPERAQUECIMENTO", "A CPU está derretendo. Corra!"),
    ("WEBCAM", "Seu gato foi visto pela webcam."),
    ("PIZZARANSOM", "Pague 1 pizza para recuperar seus arquivos."),
    ("SISTEMA", "System32 foi deletado com sucesso."),
    ("INVASÃO", "Hacker russo conectado ao seu Wi-Fi."),
    ("BOMBA", "Autodestruição em 3... 2... 1..."),
    ("ANTIVÍRUS", "Seu antivírus pediu demissão."),
    ("BLOQUEADO", "Acesso negado. Tente rezar."),
]

# (emoji, texto de cima, texto de baixo)
MEMES = [
    ("🔥🐶🔥", "ESTÁ TUDO BEM", "ISSO É FINE"),
    ("🤡", "BAIXOU CRACK DE ANTIVÍRUS", "O VÍRUS AGRADECE"),
    ("😎💾", "TENHO BACKUP", "(NÃO TENHO)"),
    ("🗿", "O VÍRUS CHEGOU", "E EU NEM PISQUEI"),
    ("😱🖥️", "O PC TÁ LENTO?", "É O VÍRUS, NÃO É O CHROME"),
    ("🐸☕", "EU NO CONTROLE DO PC", "MAS É O VÍRUS QUE MANDA"),
    ("🧠💥", "CLICOU EM 'VOCÊ GANHOU UM IPHONE'", "CLÁSSICO"),
    ("🐱💻", "GATO NO TECLADO", "FORMATOU O C:"),
    ("🫠", "SEXTA, 17:59", "PC DESLIGANDO SOZINHO"),
    ("💀", "TENTOU FECHAR O POPUP", "NASCERAM MAIS DOIS"),
    ("🍌🦠", "VÍRUS BANANA", "NÍVEL: POTASSIO"),
    ("🤝", "EU E O VÍRUS", "ATÉ O FIM (DO PC)"),
]

CORES = ["#c00000", "#0000a8", "#007a00", "#b36b00", "#7a00a8", "#00808f", "#d6006f", "#333333"]
LARGURA, ALTURA = 300, 110
MEME_W, MEME_H = 300, 270

root = tk.Tk()
root.withdraw()
tela_w = root.winfo_screenwidth()
tela_h = root.winfo_screenheight()

# imagens opcionais da pasta "memes" (png/gif)
imagens = []
for caminho in glob.glob(os.path.join(PASTA_MEMES, "*.png")) + glob.glob(os.path.join(PASTA_MEMES, "*.gif")):
    try:
        img = tk.PhotoImage(file=caminho)
        fator = max(1, max(img.width() // 280, img.height() // 220))
        imagens.append(img.subsample(fator, fator))
    except tk.TclError:
        pass

janelas = []
cancelado = False
delay = 400


def posicao(w, h):
    return random.randint(0, max(0, tela_w - w)), random.randint(0, max(0, tela_h - h))


def texto_meme(canvas, x, y, texto, tam):
    fonte = ("Impact", tam, "bold")
    for dx, dy in [(-2, -2), (2, -2), (-2, 2), (2, 2), (0, 2), (0, -2), (2, 0), (-2, 0)]:
        canvas.create_text(x + dx, y + dy, text=texto, font=fonte, fill="black", width=280)
    canvas.create_text(x, y, text=texto, font=fonte, fill="white", width=280)


def popup_virus():
    titulo, texto = random.choice(VIRUS)
    cor = random.choice(CORES)
    x, y = posicao(LARGURA, ALTURA)
    w = tk.Toplevel(root)
    w.title(titulo)
    w.geometry(f"{LARGURA}x{ALTURA}+{x}+{y}")
    w.configure(bg=cor)
    w.attributes("-topmost", True)
    tk.Label(w, text="⚠ " + titulo, bg=cor, fg="white", font=("Arial", 12, "bold")).pack(pady=(10, 2))
    tk.Label(w, text=texto, bg=cor, fg="white", wraplength=270, font=("Arial", 10)).pack()
    ligar_fechar(w, tk.Button(w, text="OK", width=8))
    janelas.append(w)


def popup_meme():
    cor = random.choice(CORES)
    x, y = posicao(MEME_W, MEME_H)
    w = tk.Toplevel(root)
    w.title("😂 MEME.exe")
    w.geometry(f"{MEME_W}x{MEME_H}+{x}+{y}")
    w.configure(bg=cor)
    w.attributes("-topmost", True)
    c = tk.Canvas(w, width=MEME_W, height=MEME_H - 40, bg=cor, highlightthickness=0)
    c.pack()
    if imagens and random.random() < 0.6:
        img = random.choice(imagens)
        c.create_image(MEME_W // 2, (MEME_H - 40) // 2, image=img)
        c.image = img
    else:
        emoji, cima, baixo = random.choice(MEMES)
        c.create_text(MEME_W // 2, (MEME_H - 40) // 2, text=emoji, font=("Arial", 54))
        texto_meme(c, MEME_W // 2, 35, cima, 18)
        texto_meme(c, MEME_W // 2, MEME_H - 75, baixo, 18)
    ligar_fechar(w, tk.Button(w, text="OK", width=8))
    janelas.append(w)


def ligar_fechar(w, botao):
    def fechar():
        w.destroy()
        if not cancelado:      # fechar um popup faz nascerem dois!
            criar_popup()
            criar_popup()
    botao.config(command=fechar)
    botao.pack(pady=6)
    w.protocol("WM_DELETE_WINDOW", fechar)


def criar_popup():
    (popup_meme if random.random() < 0.45 else popup_virus)()


def abrir_video():
    # Tenta abrir em modo "kiosk" (bem tela cheia, sem abas/barra) no Chrome/Edge;
    # se não achar nenhum desses, cai no navegador padrão normal.
    sistema = platform.system()
    candidatos = []
    if sistema == "Windows":
        candidatos = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        ]
    elif sistema == "Darwin":
        candidatos = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    else:
        candidatos = ["/usr/bin/google-chrome", "/usr/bin/chromium-browser", "/usr/bin/chromium"]

    for caminho in candidatos:
        if os.path.exists(caminho):
            subprocess.Popen([caminho, "--kiosk", "--new-window", VIDEO_URL])
            return
    webbrowser.open(VIDEO_URL)


def comando_desligar():
    sistema = platform.system()
    if sistema == "Windows":
        return "shutdown /s /t 0"          # imediato, sem aviso de "será desligado em instantes"
    if sistema == "Darwin":
        return "osascript -e 'tell app \"System Events\" to shut down'"
    return "shutdown -h now"


def tela_final():
    final = tk.Toplevel(root)
    final.configure(bg="black", cursor="none")
    final.attributes("-fullscreen", True)
    final.attributes("-topmost", True)
    final.focus_force()
    if DESLIGAR_DE_VERDADE:
        root.after(800, lambda: os.system(comando_desligar()))
    else:
        root.after(3000, root.destroy)


def tick():
    global delay
    if cancelado:
        return
    criar_popup()
    alvo = int((tela_w * tela_h) / (LARGURA * ALTURA) * 2.5)
    if len([j for j in janelas if j.winfo_exists()]) >= alvo:
        root.after(1000, tela_final)
        return
    delay = max(25, int(delay * 0.9))   # vai acelerando
    root.after(delay, tick)


def cancelar(event=None):
    global cancelado
    cancelado = True
    root.destroy()


root.bind_all("<Escape>", cancelar)
print("Pegadinha iniciada! ESC cancela enquanto os popups estão aparecendo.")
abrir_video()
root.after(500, tick)
root.mainloop()