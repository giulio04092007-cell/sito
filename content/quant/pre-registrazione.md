---
title: "Pre-registrazione"
publish: true
description: "Scrivere prima del test cosa provo, con quali dati e quali soglie servono, per evitare il sovra-adattamento."
tags: [quant]
---

> [!warning] Solo simulazioni
> Sono esperimenti di statistica su dati passati e portafogli finti, non consigli di investimento: i risultati passati non dicono niente su quelli futuri.

Pre-registrare significa scrivere **prima** del test, in un documento salvato con Git, cosa sto provando, con quali dati e cosa deve succedere per poter dire che funziona. Solo dopo guardo il risultato.

## Perché
Se provi tante regole sugli stessi dati storici e tieni quella che va meglio, trovi quasi sempre qualcosa che "funziona" per caso (sovra-adattamento). La pre-registrazione toglie questa libertà: il commit con la data dimostra che le soglie non sono state cambiate a posteriori.

## Come la uso
- Scrivo una nota dedicata e ne faccio il commit **prima** di scrivere il codice del test (ne ho raccolte 42 al 2026-12-16).
- Seguo una regola fissa: **niente altre soglie sugli stessi dati** dopo una bocciatura.
- Registro e pubblico i risultati anche quando sono negativi.
- Dal 2026-11-06 uso anche un registro anti-fortuna con posti limitati all'anno: vedi [[sharpe-deflazionato]].

## Collegamenti
- Si usa insieme a [[cassaforte-fuori-campione]] e [[sharpe-deflazionato]]
- Il confronto è sempre con [[battere-il-mercato]]
