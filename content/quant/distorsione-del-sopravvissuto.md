---
title: "Distorsione del sopravvissuto"
publish: true
description: "Perché testare solo le aziende che esistono oggi falsa i backtest e come ho misurato questo effetto sui dati USA ed europei."
tags: [quant]
---

> [!warning] Solo simulazioni
> Sono esperimenti di statistica su dati passati e portafogli finti, non consigli di investimento: i risultati passati non dicono niente su quelli futuri.

Se fai un backtest usando **solo le aziende che esistono oggi**, escludi senza volerlo quelle fallite o uscite dall'indice. Così il passato sembra più bello di quanto fosse davvero.

## Cosa è successo nei miei esperimenti
- Il primo modello sulle 134 aziende di oggi mostrava **+5,7% di alfa**: era tutta distorsione. Passando all'S&P 500 **storico** (1.209 simboli), l'effetto è sparito (IC −0,004; −0,002 dopo le correzioni dei dati).
- Anche il risultato in **Europa** (alfa +4,1%) era viziato perché usava 60 aziende di oggi.
- Su Yahoo Finance sono disponibili i prezzi solo del **66%** dei membri S&P del 2010 (98% nel 2025): tutte le azioni disponibili a peso uguale fanno +14,5% **lordo** "da sole".
- In una misura del 2026-11-06 ho stimato il difetto medio dal 2010 in **+1,1 punti l'anno** (2004-2019 per lo più +1/+3 punti, dal 2020 vicino a 0); il primo anno con copertura sempre ≥ 85% è il **2019**. Una pre-registrazione precedente indicava il **2020** "con i dati di oggi", quindi il confine tra dati sporchi e puliti sta tra 2019 e 2020.
- Conseguenza: il vantaggio della strategia fondamentale C (+12,4% contro +10,9%), una volta corretto, vale circa **+0,4 punti l'anno**, cioè quasi niente.

## Regola nata da qui
Le regole simulate sulle azioni USA devono battere il mercato **anche dal primo anno pulito** (copertura ≥ 85%: 2019-2020). Questa regola riguarda tutte le mie strategie con azioni USA: la fondamentale C, la combinata D, l'aggressiva E e quella di breve termine F.

## Collegamenti
- Riguarda le [[strategie-campioni]]
