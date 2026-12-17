"""crea_grafici.py - Disegna i grafici del portfolio dai dati veri del laboratorio quant.

Legge i risultati già calcolati in ~/assistente/dati (che NON vengono pubblicati)
e salva solo le immagini SVG in content/immagini/.

Uso: python3 grafici/crea_grafici.py
"""
import json
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.ticker
import matplotlib.pyplot as plt
import pandas as pd

DATI = Path.home() / "assistente" / "dati"
WIKI = Path.home() / "secondo-cervello" / "wiki" / "esperimenti" / "tutte-le-preregistrazioni.md"
USCITA = Path(__file__).resolve().parent.parent / "content" / "immagini"
ANTEPRIMA = Path(__file__).resolve().parent / "anteprime"  # PNG solo per controllo, non pubblicati

# colori del tema (coppia controllata col validatore della palette su sfondo scuro)
SFONDO = "#060b1a"
STRATEGIA = "#11A9CC"
MERCATO = "#D08A30"
TESTO = "#c9d6f2"
TESTO_DEBOLE = "#6f84ad"
GRIGLIA = "#16284a"


def stile():
    """Impostazioni comuni a tutti i grafici: sfondo scuro, assi leggeri, testo chiaro."""
    plt.rcParams.update({
        "figure.facecolor": SFONDO, "axes.facecolor": SFONDO, "savefig.facecolor": SFONDO,
        "axes.edgecolor": GRIGLIA, "axes.labelcolor": TESTO, "text.color": TESTO,
        "xtick.color": TESTO_DEBOLE, "ytick.color": TESTO_DEBOLE,
        "axes.grid": True, "grid.color": GRIGLIA, "grid.linewidth": 0.8,
        "axes.spines.top": False, "axes.spines.right": False,
        "font.family": "sans-serif", "font.size": 11, "svg.fonttype": "none",
    })


def euro(x, _pos=None):
    """Formatta un numero come euro all'italiana: 1.500 €."""
    return f"{x:,.0f} €".replace(",", ".")


def serie(punti):
    """Lista di [data, valore] -> serie pandas con le date come indice."""
    s = pd.Series({pd.Timestamp(d): v for d, v in punti})
    return s.sort_index()


def cass_sviluppo_annuo():
    """Rendimento annuo della variante C10 nella fase di sviluppo."""
    d = json.loads((DATI / "ricerca_b_v4.json").read_text(encoding="utf-8"))
    return d["candidati"]["C10"]["annuo"]


def grafico_cassaforte():
    """Due pannelli: la variante C10 contro il mercato nello sviluppo (2006-2017) e nella cassaforte (2018-2026)."""
    sim = json.loads((DATI / "simulatore_strategie.json").read_text(encoding="utf-8"))["strategie"]
    cass = json.loads((DATI / "ricerca_b_v4.json").read_text(encoding="utf-8"))["cassaforte"]

    svil_c10 = serie(sim["C10"]["punti"]).loc[:"2017-12-31"]
    svil_merc = serie(sim["mercato"]["punti"]).loc[:"2017-12-31"]
    cass_c10 = serie(cass["scelto"]["storia"])
    cass_merc = serie(cass["mercato"]["storia"])

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.4))
    pannelli = [
        (a1, svil_c10, svil_merc, "Sviluppo 2006-2017: sembra perfetta"),
        (a2, cass_c10, cass_merc, "Cassaforte 2018-2026: dati mai visti"),
    ]
    for ax, c10, merc, titolo in pannelli:
        ax.plot(merc.index, merc.values, color=MERCATO, linewidth=2)
        ax.plot(c10.index, c10.values, color=STRATEGIA, linewidth=2)
        ax.set_title(titolo, loc="left", fontsize=12, color=TESTO, pad=10)
        ax.set_yscale("log")
        ax.yaxis.set_major_formatter(euro)
        ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        ax.xaxis.set_major_locator(mdates.YearLocator(3 if ax is a1 else 2))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        # nome della linea alla fine (niente legenda separata)
        ax.annotate("variante C10", (c10.index[-1], c10.values[-1]), xytext=(6, 0), textcoords="offset points",
                    color=TESTO, fontsize=10, va="center")
        ax.annotate("mercato", (merc.index[-1], merc.values[-1]), xytext=(6, 0), textcoords="offset points",
                    color=TESTO, fontsize=10, va="center")
        ax.margins(x=0.02)

    # la perdita massima ufficiale della cassaforte (calcolata sui dati giornalieri)
    calo = cass["scelto"]["perdita_max"]
    minimo = cass_c10.loc[:"2020-12-31"].idxmin()
    a2.annotate(f"perdita massima {calo:.0%}".replace("-", "−"), xy=(minimo, cass_c10[minimo]),
                xytext=(minimo + pd.Timedelta(days=200), cass_c10[minimo] * 0.55), color=TESTO, fontsize=10,
                arrowprops={"arrowstyle": "->", "color": TESTO_DEBOLE})
    a1.annotate(f"+{cass_sviluppo_annuo():.1%} l'anno".replace(".", ","), xy=(svil_c10.index[-30], svil_c10.values[-30]),
                xytext=(-150, 10), textcoords="offset points", color=TESTO, fontsize=10)

    fig.text(0.01, 0.01, "Simulazione con 2.000 € iniziali, costi e tasse italiane inclusi; scala logaritmica; perdita massima sui dati giornalieri.",
             fontsize=9, color=TESTO_DEBOLE)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.subplots_adjust(right=0.9, wspace=0.42)
    fig.savefig(USCITA / "cassaforte.svg")
    fig.savefig(ANTEPRIMA / "cassaforte.png", dpi=110)
    plt.close(fig)
    return {"svil_annuo": None, "calo": calo}


def grafico_sopravvissuti():
    """Barre: di quanti punti all'anno la distorsione del sopravvissuto gonfiava il backtest, anno per anno."""
    d = json.loads((DATI / "quant" / "sopravvissuti.json").read_text(encoding="utf-8"))
    anni = sorted(d["per_anno"])
    valori = [d["per_anno"][a] * 100 for a in anni]
    media = d["difetto_medio_dal_2010"] * 100

    fig, ax = plt.subplots(figsize=(11, 4))
    ax.bar(anni, valori, color=STRATEGIA, width=0.7)
    ax.axhline(0, color=TESTO_DEBOLE, linewidth=1)
    ax.axhline(media, color=TESTO, linewidth=1, linestyle="--")
    ax.set_axisbelow(True)
    ax.set_ylabel("punti percentuali di rendimento in più")
    ax.set_title("Quanto gonfiava il backtest usare solo le aziende sopravvissute\n"
                 f"linea tratteggiata = media dal 2010: +{media:.1f} punti l'anno".replace(".", ","),
                 loc="left", fontsize=12, pad=10, linespacing=1.6)
    ax.grid(axis="x", visible=False)
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    fig.text(0.01, 0.01, "Azioni di oggi a peso uguale meno l'indice a peso uguale reale (RSP). Dati: laboratorio quant di Giulio.",
             fontsize=9, color=TESTO_DEBOLE)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(USCITA / "sopravvissuti.svg")
    fig.savefig(ANTEPRIMA / "sopravvissuti.png", dpi=110)
    plt.close(fig)


def grafico_preregistrazioni():
    """Barre orizzontali: come sono finite le 42 pre-registrazioni."""
    righe = [r for r in WIKI.read_text(encoding="utf-8").split("\n") if re.match(r"^\| 20\d\d-", r)]
    nomi = {"🔧": "regole del laboratorio", "❌": "idee bocciate", "✅": "idee passate",
            "📊": "misure", "⏳": "in prova dal vivo"}
    conta = {k: 0 for k in nomi}
    for r in righe:
        esito = r.split("|")[4]
        for simbolo in nomi:
            if simbolo in esito:
                conta[simbolo] += 1
                break
    ordine = ["❌", "✅", "⏳", "📊", "🔧"]
    etichette = [nomi[k] for k in ordine][::-1]
    valori = [conta[k] for k in ordine][::-1]

    fig, ax = plt.subplots(figsize=(11, 3.4))
    ax.set_axisbelow(True)
    barre = ax.barh(etichette, valori, color=STRATEGIA, height=0.6)
    for b, v in zip(barre, valori):
        ax.text(b.get_width() + 0.3, b.get_y() + b.get_height() / 2, str(v), va="center", color=TESTO, fontsize=11)
    ax.set_title(f"Come sono finite le {len(righe)} pre-registrazioni", loc="left", fontsize=12, pad=10)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", colors=TESTO, labelsize=11)
    ax.set_xlim(0, max(valori) + 3)
    fig.tight_layout()
    fig.savefig(USCITA / "preregistrazioni.svg")
    fig.savefig(ANTEPRIMA / "preregistrazioni.png", dpi=110)
    plt.close(fig)
    return conta, len(righe)


if __name__ == "__main__":
    USCITA.mkdir(parents=True, exist_ok=True)
    ANTEPRIMA.mkdir(exist_ok=True)
    stile()
    print("cassaforte:", grafico_cassaforte())
    grafico_sopravvissuti()
    print("pre-registrazioni:", grafico_preregistrazioni())
