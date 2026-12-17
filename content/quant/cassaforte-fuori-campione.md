---
title: "Cassaforte (prova fuori campione)"
publish: true
description: "Dividere i dati storici tra sviluppo e una cassaforte finale aperta una sola volta per verificare se una strategia regge."
tags: [quant]
---

> [!warning] Solo simulazioni
> Sono esperimenti di statistica su dati passati e portafogli finti, non consigli di investimento: i risultati passati non dicono niente su quelli futuri.

Nelle mie simulazioni divido i dati storici in due parti: una fase di **sviluppo** (dove si sceglie la regola) e una **cassaforte** (anni tenuti chiusi e aperti **una volta sola** alla fine). Se la regola scelta non regge nella cassaforte, è bocciata.

## Esempi
- In una delle prime strategie testate (sviluppo 2006-2017, cassaforte 2018-oggi, aperta il 2026-10-25), la variante risultata vincente nello sviluppo è stata bocciata fuori campione.
- Una strategia di breve termine (cassaforte 2019-2026) ha reso +11,2% contro +12,1% del mercato, quindi è stata bocciata.

## Perché funziona
I dati di sviluppo si possono "consumare" a forza di tentativi; la cassaforte no, perché si guarda una volta sola. È un metodo che va usato insieme alla [[pre-registrazione]].

## Collegamenti
- [[pre-registrazione]]
- Misura di supporto: [[sharpe-deflazionato]]
