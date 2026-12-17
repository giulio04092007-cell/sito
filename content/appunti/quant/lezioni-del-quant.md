---
title: "Le lezioni dei miei esperimenti quant"
publish: true
description: "Sintesi di ciò che ho imparato da 42 pre-registrazioni tra backtest, costi, tasse italiane e verifiche dal vivo."
tags: [quant]
---

> [!warning] Solo simulazioni
> Sono esperimenti di statistica su dati passati e portafogli finti, non consigli di investimento: i risultati passati non dicono niente su quelli futuri.

Ecco cosa insegnano, messe insieme, le 42 pre-registrazioni che ho raccolto fino al 2026-12-16 nelle mie simulazioni.

1. **Battere il mercato è difficile davvero.** Ho avuto 13 pre-registrazioni con prove di rendimento bocciate (14 prove contando due varianti separate) e una sola idea nuova passata sul passato (le altre due prove superate erano un filtro sui bilanci e una prova di robustezza), per di più di pochissimo (+0,1 punti, ma con perdita massima un punto peggiore e approvata prima delle attuali regole anti-fortuna).
2. **I vantaggi grandi erano quasi sempre distorsioni.** Il +5,7% di alfa del primo modello era tutto effetto dei sopravvissuti; corretto, il vantaggio della strategia fondamentale C vale circa +0,4 punti → [[distorsione-del-sopravvissuto|distorsione del sopravvissuto]].
3. **Costi e tasse italiane pesano molto sul trading attivo.** Trend e breve termine riducono le perdite ma, al netto, quasi sempre rendono **meno del mercato** (le uniche eccezioni nei test passati sono un paio di varianti di lungo periodo dal 2006 a +1,2 punti dopo una rettifica, e una variante dal 2018 non ancora validata) → [[tasse-e-costi-trading|tasse e costi nel trading simulato]], [[trend-media-10-mesi|trend: media a 10 mesi]].
4. **Nei miei test la scelta delle azioni ha aiutato, l'analisi tecnica no.** Contro portafogli casuali ("scimmie") le strategie campioni C (fondamentale), D (combinata) ed E (aggressiva) vincono; aggiungere filtri tecnici sulle singole componenti toglie rendimento.
5. **Più rendimento = più rischio.** C ed E perdono più del mercato nei crolli (−42% e −68% contro −34%; D invece −29%), e tutte e tre perdono più della maggior parte dei portafogli casuali → [[strategie-campioni|le strategie campioni (C, D, E, F)]].
6. **Dal 2019 (dati puliti) C e D stanno sotto il mercato.** I backtest lunghi sono troppo ottimisti → [[strategie-campioni|le strategie campioni (C, D, E, F)]].
7. **Il metodo funziona:** pre-registrazione e cassaforte hanno fermato più volte risultati che sembravano ottimi. Per esempio, una variante molto spinta aveva +42,7% nello sviluppo e **anche DSR 1,00**, ma in cassaforte, pur rendendo +14,9% l'anno, ha avuto un crollo massimo del −80%: l'ha fermata solo la cassaforte → [[pre-registrazione|pre-registrazione]], [[cassaforte-fuori-campione|cassaforte (prova fuori campione)]].
8. **Il verdetto vero arriva solo dal vivo**, dopo 2-3 anni → [[giudizio-dal-vivo|giudizio dal vivo]].

## Domanda aperta
Se dopo 756 giorni nessuna strategia campione batte il mercato in modo credibile, per me la conclusione più ragionevole sarebbe che **comprare e tenere il mercato** funziona meglio delle mie strategie (ipotesi da verificare con il monitoraggio simulato dal vivo).

## Collegamenti
- [[distorsione-del-sopravvissuto|distorsione del sopravvissuto]]
- [[tasse-e-costi-trading|tasse e costi nel trading simulato]]
- [[trend-media-10-mesi|trend: media a 10 mesi]]
- [[strategie-campioni|le strategie campioni (C, D, E, F)]]
- [[pre-registrazione|pre-registrazione]]
- [[cassaforte-fuori-campione|cassaforte (prova fuori campione)]]
- [[giudizio-dal-vivo|giudizio dal vivo]]
