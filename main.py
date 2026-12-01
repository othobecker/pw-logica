# def saudacao ():
#     print("Olá")
#     print("Tudo bem?")

# saudacao()
# saudacao()

import glob
import os
import platform
import random
import shutil
import subprocess
import tkinter as tk
import webbrowser

# ----------------- CONFIGURAÇÃO -----------------
# ATENÇÃO: com DESLIGAR_DE_VERDADE = True, o PC desliga de verdade no final,
# sem nenhum aviso adicional. Salve tudo antes de rodar o script!
DESLIGAR_DE_VERDADE = True
PASTA_MEMES = "memes"        # opcional: coloque imagens .png/.gif aqui e elas entram nos popups
VIDEO_URL = "https://www.youtube.com/watch?v=SWDaqZDNbsM&list=RDSWDaqZDNbsM&start_radio=1"
POPUPS_AO_FECHAR = 11        # quantos popups novos nascem ao fechar um
TOCAR_SOM = True             # bipe de susto a cada popup novo (Windows; bell no terminal fora dele)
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
LARGURA, ALTURA = 500, 300
MEME_W, MEME_H = 500, 270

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


def tocar_som():
    """Bipe curto ao abrir cada popup. Silencioso se TOCAR_SOM = False ou se falhar."""
    if not TOCAR_SOM:
        return
    try:
        if platform.system() == "Windows":
            import winsound
            winsound.Beep(random.randint(600, 1800), 120)
        else:
            print("\a", end="", flush=True)
    except Exception:
        pass


def posicao(w, h):
    return random.randint(0, max(0, tela_w - w)), random.randint(0, max(0, tela_h - h))


def texto_meme(canvas, x, y, texto, tam):
    fonte = ("Impact", tam, "bold")
    for dx, dy in [(-2, -2), (2, -2), (-2, 2), (2, 2), (0, 2), (0, -2), (2, 0), (-2, 0)]:
        canvas.create_text(x + dx, y + dy, text=texto, font=fonte, fill="black", width=280)
    canvas.create_text(x, y, text=texto, font=fonte, fill="white", width=280)


def criar_janela_base(largura, altura, titulo, cor):
    """Cria e posiciona a janela Toplevel compartilhada pelos dois tipos de popup."""
    x, y = posicao(largura, altura)
    w = tk.Toplevel(root)
    w.title(titulo)
    w.geometry(f"{largura}x{altura}+{x}+{y}")
    w.configure(bg=cor)
    w.attributes("-topmost", True)
    w.after(50, w.focus_force)  # tenta recuperar o foco do navegador em modo kiosk
    return w


def popup_virus():
    titulo, texto = random.choice(VIRUS)
    cor = random.choice(CORES)
    w = criar_janela_base(LARGURA, ALTURA, titulo, cor)
    tk.Label(w, text="⚠ " + titulo, bg=cor, fg="white", font=("Arial", 12, "bold")).pack(pady=(10, 2))
    tk.Label(w, text=texto, bg=cor, fg="white", wraplength=270, font=("Arial", 10)).pack()
    ligar_fechar(w, tk.Button(w, text="OK", width=8))
    janelas.append(w)
    tocar_som()


def popup_meme():
    cor = random.choice(CORES)
    w = criar_janela_base(MEME_W, MEME_H, "😂 MEME.exe", cor)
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
    tocar_som()


def ligar_fechar(w, botao):
    def fechar():
        w.destroy()
        if not cancelado:      # fechar um popup faz nascerem vários!
            for _ in range(POPUPS_AO_FECHAR):
                criar_popup()
    botao.config(command=fechar)
    botao.pack(pady=6)
    w.protocol("WM_DELETE_WINDOW", fechar)


def criar_popup():
    (popup_meme if random.random() < 0.45 else popup_virus)()


def encontrar_navegador_kiosk():
    """Procura um Chrome/Chromium/Edge para abrir o vídeo em modo kiosk.
    Retorna o comando pronto para subprocess.Popen, ou None se não achar nada."""
    sistema = platform.system()

    if sistema == "Windows":
        candidatos = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        ]
        for caminho in candidatos:
            if os.path.exists(caminho):
                return [caminho, "--kiosk", "--new-window", VIDEO_URL]
        return None

    if sistema == "Darwin":
        if os.path.exists("/Applications/Google Chrome.app"):
            return ["open", "-a", "Google Chrome", "--args", "--kiosk", VIDEO_URL]
        return None

    # Linux: procura no PATH (cobre instalações via apt, snap, etc.) e, por
    # último, tenta o Chromium via Flatpak.
    for nome in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        caminho = shutil.which(nome)
        if caminho:
            return [caminho, "--kiosk", "--new-window", VIDEO_URL]
    if shutil.which("flatpak"):
        return ["flatpak", "run", "org.chromium.Chromium", "--kiosk", VIDEO_URL]
    return None


def abrir_video():
    comando = encontrar_navegador_kiosk()
    if comando:
        try:
            subprocess.Popen(comando)
            return
        except OSError as erro:
            print(f"Não consegui abrir em modo kiosk ({erro}); usando o navegador padrão.")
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

    barra = tk.Canvas(final, width=400, height=24, bg="black", highlightthickness=1,
                       highlightbackground="white")
    barra.place(relx=0.5, rely=0.5, anchor="center")
    tk.Label(final, text="Finalizando...", bg="black", fg="white",
             font=("Consolas", 11)).place(relx=0.5, rely=0.46, anchor="center")

    def animar(progresso=0):
        barra.delete("all")
        barra.create_rectangle(0, 0, 4 * progresso, 24, fill="#00c04b", outline="")
        if progresso < 100:
            root.after(25, animar, progresso + 2)
        elif DESLIGAR_DE_VERDADE:
            try:
                os.system(comando_desligar())
            except Exception as erro:
                print(f"Não consegui desligar automaticamente: {erro}")
        else:
            root.after(500, root.destroy)

    animar()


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