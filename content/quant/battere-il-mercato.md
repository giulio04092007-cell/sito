---
title: "Battere il mercato (il confronto giusto)"
publish: true
description: "Come valuto una strategia simulata: rendimento netto e perdita massima rispetto al mercato comprato e tenuto."
tags: [quant]
---

> [!warning] Solo simulazioni
> Sono esperimenti di statistica su dati passati e portafogli finti, non consigli di investimento: i risultati passati non dicono niente su quelli futuri.

Il mio obiettivo in questi esperimenti è **battere il mercato comprato e tenuto**: una strategia simulata vale solo se, al netto di costi e tasse, rende più di comprare l'indice e non toccarlo, **senza perdere di più** nei crolli.

## Il riferimento usato
- Nel confronto principale uso il 100% di un ETF azionario globale (**SWDA**) comprato al primo giro e mai toccato.
- Nei backtest sulle azioni USA uso l'**S&P 500** con dividendi.
- Il confronto è sempre **netto contro netto**, cioè dopo aver tolto costi e tasse da entrambe le parti.

## Due misure insieme
1. **Rendimento annuo netto** (es. "+12,4% contro +10,9%").
2. **Perdita massima** dal punto più alto (es. "−42% contro −34%").

Una strategia che rende di più ma perde molto di più nei crolli non la considero migliore: ad esempio, in un mio esperimento precedente una variante era arrivata a +14,9% annuo, ma con una perdita massima del −80%.

## Collegamenti
- Il vantaggio può essere finto: vedi [[distorsione-del-sopravvissuto]]
- Dal vivo il giudizio arriva dopo 252, 504 o 756 giorni: vedi [[giudizio-dal-vivo]]
