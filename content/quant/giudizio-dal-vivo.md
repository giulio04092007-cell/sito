---
title: "Giudizio dal vivo"
publish: true
description: "Come valuto le strategie simulate in tempo reale dopo i backtest, in base ai giorni di borsa trascorsi."
tags: [quant]
---

> [!warning] Solo simulazioni
> Sono esperimenti di statistica su dati passati e portafogli finti, non consigli di investimento: i risultati passati non dicono niente su quelli futuri.

Dopo i backtest, faccio girare le strategie **dal vivo in simulazione** e le giudico solo dopo abbastanza giorni di borsa.

| Giorni di borsa | Giudizio |
|---|---|
| < 252 (≈ 1 anno) | troppo presto |
| 252 | solo informativo |
| 504 (≈ 2 anni) | "sotto osservazione" se sotto il mercato |
| 756 (≈ 3 anni) | sotto il mercato → proposta di archiviazione; t ≥ 1,645 → "batte il mercato in modo credibile"; altrimenti "non distinguibile" |

Per questo, sotto i 63 giorni di borsa (circa 3 mesi) non do nessun giudizio: sono troppo pochi.

## Collegamenti
- Si basa su [[battere-il-mercato]]
- Riguarda le [[strategie-campioni]] e alle loro varianti
