import tkinter as tk
from tkinter import ttk, messagebox
import urllib.request
import json
from datetime import datetime

# ── Busca cotação em tempo real ──────────────────────────────────────────────
def buscar_cotacao():
    try:
        url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
        with urllib.request.urlopen(url, timeout=5) as response:
            data = json.loads(response.read())
        taxa = float(data["USDBRL"]["bid"])
        return taxa
    except Exception:
        return None

# ── Lógica de conversão ───────────────────────────────────────────────────────
def converter():
    texto = entry_dolar.get().strip().replace(",", ".")
    if not texto:
        messagebox.showwarning("Campo vazio", "Por favor, insira um valor em dólar.")
        return
    try:
        valor_dolar = float(texto)
        if valor_dolar < 0:
            messagebox.showwarning("Valor inválido", "O valor não pode ser negativo.")
            return
    except ValueError:
        messagebox.showerror("Erro", "Digite um número válido.")
        return

    taxa = taxa_atual[0]
    resultado = valor_dolar * taxa
    lbl_resultado.config(text=f"R$ {resultado:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    lbl_taxa_info.config(text=f"Cotação usada: 1 USD = R$ {taxa:.4f}")

def atualizar_cotacao():
    lbl_status.config(text="🔄 Atualizando...")
    root.update()
    taxa = buscar_cotacao()
    if taxa:
        taxa_atual[0] = taxa
        agora = datetime.now().strftime("%d/%m/%Y %H:%M")
        lbl_status.config(text=f"✅ Cotação ao vivo  •  1 USD = R$ {taxa:.4f}  •  {agora}")
    else:
        lbl_status.config(text=f"⚠️ Sem internet — cotação fixa: 1 USD = R$ {taxa_atual[0]:.4f}")

def limpar():
    entry_dolar.delete(0, tk.END)
    lbl_resultado.config(text="R$ 0,00")
    lbl_taxa_info.config(text="")
    entry_dolar.focus()

# ── Taxa de fallback ─────────────────────────────────────────────────────────
TAXA_FALLBACK = 5.70
taxa_atual = [TAXA_FALLBACK]

# ── Interface ────────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Conversor USD → BRL")
root.geometry("480x400")
root.resizable(False, False)
root.configure(bg="#0f172a")

# Cores
BG       = "#0f172a"
CARD     = "#1e293b"
ACCENT   = "#38bdf8"
GREEN    = "#4ade80"
TEXT     = "#f1f5f9"
SUBTEXT  = "#94a3b8"
BTN_HVR  = "#0284c7"

# Estilo ttk
style = ttk.Style()
style.theme_use("clam")

# ── Cabeçalho ────────────────────────────────────────────────────────────────
header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=30, pady=(24, 6))

tk.Label(header, text="💱", font=("Segoe UI Emoji", 28), bg=BG).pack(side="left")
tk.Label(header, text="  Conversor de Moeda",
         font=("Segoe UI", 20, "bold"), fg=TEXT, bg=BG).pack(side="left")

# ── Status cotação ────────────────────────────────────────────────────────────
lbl_status = tk.Label(root, text="", font=("Segoe UI", 9), fg=SUBTEXT, bg=BG)
lbl_status.pack()

# ── Card principal ────────────────────────────────────────────────────────────
card = tk.Frame(root, bg=CARD, bd=0, relief="flat")
card.pack(fill="x", padx=30, pady=12, ipady=20)

tk.Label(card, text="Valor em Dólar (USD)",
         font=("Segoe UI", 11), fg=SUBTEXT, bg=CARD).pack(pady=(16, 4))

frame_entry = tk.Frame(card, bg=CARD)
frame_entry.pack()
tk.Label(frame_entry, text="$", font=("Segoe UI", 18, "bold"), fg=ACCENT, bg=CARD).pack(side="left")
entry_dolar = tk.Entry(frame_entry, font=("Segoe UI", 22, "bold"), width=12,
                       fg=TEXT, bg="#334155", insertbackground=TEXT,
                       bd=0, relief="flat", highlightthickness=2,
                       highlightbackground=CARD, highlightcolor=ACCENT)
entry_dolar.pack(side="left", ipady=6, padx=4)
entry_dolar.focus()

# ── Botões ────────────────────────────────────────────────────────────────────
frame_btns = tk.Frame(card, bg=CARD)
frame_btns.pack(pady=16)

def on_enter(btn, color): btn.config(bg=color)
def on_leave(btn, color): btn.config(bg=color)

btn_conv = tk.Button(frame_btns, text="  Converter  ", command=converter,
                     font=("Segoe UI", 12, "bold"), fg="#0f172a", bg=ACCENT,
                     activebackground=BTN_HVR, activeforeground="white",
                     bd=0, relief="flat", padx=10, pady=8, cursor="hand2")
btn_conv.pack(side="left", padx=6)
btn_conv.bind("<Enter>", lambda e: btn_conv.config(bg=BTN_HVR))
btn_conv.bind("<Leave>", lambda e: btn_conv.config(bg=ACCENT))

btn_limpar = tk.Button(frame_btns, text="  Limpar  ", command=limpar,
                       font=("Segoe UI", 12), fg=TEXT, bg="#334155",
                       activebackground="#475569", activeforeground=TEXT,
                       bd=0, relief="flat", padx=10, pady=8, cursor="hand2")
btn_limpar.pack(side="left", padx=6)

btn_atualizar = tk.Button(frame_btns, text="🔄", command=atualizar_cotacao,
                          font=("Segoe UI", 12), fg=SUBTEXT, bg=CARD,
                          activebackground=CARD, bd=0, relief="flat", cursor="hand2")
btn_atualizar.pack(side="left", padx=2)

# ── Resultado ─────────────────────────────────────────────────────────────────
tk.Label(card, text="Valor em Real (BRL)",
         font=("Segoe UI", 11), fg=SUBTEXT, bg=CARD).pack()

lbl_resultado = tk.Label(card, text="R$ 0,00",
                          font=("Segoe UI", 30, "bold"), fg=GREEN, bg=CARD)
lbl_resultado.pack(pady=(4, 2))

lbl_taxa_info = tk.Label(card, text="", font=("Segoe UI", 9), fg=SUBTEXT, bg=CARD)
lbl_taxa_info.pack(pady=(0, 12))

# Pressionar Enter converte automaticamente
root.bind("<Return>", lambda e: converter())

# Busca cotação ao iniciar
root.after(100, atualizar_cotacao)

root.mainloop()
