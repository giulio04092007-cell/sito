---
title: "Trend: media a 10 mesi"
publish: true
description: "Cosa succede nelle simulazioni quando si esce dal mercato sotto la media mobile a 10 mesi, tenendo conto di tasse e costi italiani."
tags: [quant]
---

> [!warning] Solo simulazioni
> Sono esperimenti di statistica su dati passati e portafogli finti, non consigli di investimento: i risultati passati non dicono niente su quelli futuri.

L'idea di questa regola è semplice: si resta investiti quando il prezzo di fine mese è **sopra la media degli ultimi 10 fine mese**, e si esce in liquidità quando scende sotto.

## Cosa hanno mostrato le prove
- In uno studio su 16 regole sull'S&P 500 dal 1935 è passata **solo questa regola** (t 3,19 sul periodo 1935-2009).
- Tuttavia, nelle mie simulazioni dei sistemi completi, con le tasse italiane **non conveniva**: ogni uscita fa pagare subito le tasse sui guadagni degli ETF, e inoltre nei test l'oro riduceva le perdite quanto il filtro di trend.
- L'idea di applicare il trend "solo dove la volatilità è alta" si è rivelata utile in **0 casi su 53** ETF.
- Applicare la tecnica sulle componenti della strategia combinata D e di quella aggressiva E **toglie** rendimento (D −2,5 punti l'anno, E −7,0 punti l'anno), anche se in D riduce la perdita massima di 5 punti.

## Lezione
Il trend **riduce le perdite** ma, con costi e tasse italiane, quasi sempre **rende meno** del mercato comprato e tenuto.

## Collegamenti
- Costi e tasse: [[tasse-e-costi-trading]]
