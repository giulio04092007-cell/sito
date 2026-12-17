---
title: "Tasse e costi nel trading simulato"
publish: true
description: "Le regole fiscali italiane e le commissioni usate nei miei simulatori, e quanto pesano sul rendimento delle strategie attive."
tags: [quant]
---

> [!warning] Solo simulazioni
> Sono esperimenti di statistica su dati passati e portafogli finti, non consigli di investimento: i risultati passati non dicono niente su quelli futuri.

Nei miei simulatori applico le regole fiscali italiane e le commissioni di **Interactive Brokers**, perché senza di loro quasi tutte le strategie attive sembrano molto migliori di quanto siano nella realtà.

## Tasse (regime dichiarativo)
- ETF: aliquota del 26%; i guadagni sono "redditi di capitale", quindi **non** si compensano con le perdite.
- Azioni, ETC (oro), criptovalute: sono "redditi diversi", le perdite vanno nello **zainetto fiscale** per 4 anni.
- Criptovalute al 33% dal 2026; dividendi USA al **37,1%** (= 1 − 0,85 × 0,74).
- Guadagni e perdite dello stesso anno si sommano in qualunque ordine; ci sono due zainetti separati, uno per le criptovalute e uno per gli altri redditi diversi.
- Imposta di bollo dello 0,2% l'anno.

## Costi di intermediazione usati
- ETF: 0,05% (minimo 1,25 €, massimo 29 €); bitcoin 0,18%; spread stimato 0,1-0,2%.
- Azioni USA: 0,005 $/azione (minimo 1 $, massimo 1%) + spread 0,05% + cambio valuta 0,03%.

## Cosa hanno insegnato le simulazioni
- In un primo sistema completo con 291 ordini si arrivava a **1.455 € di commissioni su 2.000 €** di capitale (senza commissioni avrebbe reso +8,2% invece di +5,4%).
- Nel breve termine, con 100 operazioni da 1.600 € l'anno serve un **13,1% lordo** per pareggiare un **mercato all'8%** su 10 anni.

## Collegamenti
- Spiega perché spesso fallisce la regola [[trend-media-10-mesi]]
