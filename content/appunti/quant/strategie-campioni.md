---
title: "Le strategie campioni (C, D, E, F)"
publish: true
description: "Descrizione e risultati simulati delle quattro strategie principali confrontate con il mercato, al netto di costi e tasse."
tags: [quant]
---

> [!warning] Solo simulazioni
> Sono esperimenti di statistica su dati passati e portafogli finti, non consigli di investimento: i risultati passati non dicono niente su quelli futuri.

Sono le quattro strategie simulate "titolari" dei miei esperimenti. C, D ed E fanno parte del laboratorio principale; **F è un sistema separato** di breve termine con regole proprie.

| Campione | Cosa fa | Backtest 2010-07 → 2026-09 (prima della correzione fiscale) |
|---|---|---|
| **C** fondamentale | 12 azioni S&P 500 scelte per **rendimento azionisti**, ogni 3 mesi; F-score ≥ 6 e cassa libera > 0; esclusione dei bilanci "rossi" dal gennaio 2027 | +12,4%/anno, perdita −42% (mercato +10,9%, −34%) |
| **D** combinata | 50% 10 azioni (fondamentali + filtro tecnico) + 15% mondo + 20% oro + 15% cripto | +13,5%, −29% |
| **E** aggressiva | 50% 5 azioni per slancio + 50% bitcoin/ethereum | +28,0%, −68% |
| **F** breve termine | inversione a 10 giorni, 5 titoli, ogni 5 giorni, sopra la media a 200 giorni | bocciata in cassaforte (2019-2026: +11,2% contro +12,1%, perdita −34% uguale al mercato) ma monitorata dal vivo in simulazione |

Le lettere sono i nomi interni delle strategie. Per chi non è del mestiere: il **rendimento per gli azionisti** è quanto un'azienda restituisce con dividendi e riacquisti di azioni; l'**F-score** è un punteggio da 0 a 9 sulla solidità del bilancio; i bilanci "rossi" sono quelli con segnali d'allarme, che dal 2027 vengono esclusi.

**Con le tasse corrette (2010-07 → 2026-11):** C +12,57%, D +13,08%, E +24,60%, mercato +10,64%.

## Attenzione (da leggere insieme ai numeri)
- Corretto per i sopravvissuti, il vantaggio di C vale circa **+0,4 punti** (stima fatta sui numeri prima della correzione fiscale: [[distorsione-del-sopravvissuto|distorsione del sopravvissuto]]).
- Dal 2019 (primo anno con dati puliti) **C e D stanno sotto il mercato** (C +12,98%, D +12,79% contro +14,65% con le tasse corrette).
- C e D stanno sopra il mercato solo in **7 anni su 16**, E in 8: il vantaggio è concentrato in pochi anni.
- Il vantaggio di D dipende dalle criptovalute; quello di E viene quasi tutto dal 2016-2020. Per confronto, in uno studio precedente il **solo bitcoin** faceva +36,6% l'anno con una perdita massima di −83%: più rendimento di E, ma con crolli molto più profondi.
- **Dal vivo in simulazione** le strategie sono seguite da poche settimane: troppo presto per giudicare ([[giudizio-dal-vivo|giudizio dal vivo]]).
- Contro 100 portafogli casuali ("scimmie") che scelgono azioni a caso, C, D ed E battono rispettivamente il 99%, il 97% e il 100%: **la scelta delle azioni vale**, mentre il limite di C è il peso uguale rispetto alle grandi aziende dell'indice.

## Collegamenti
- Si basano su [[tasse-e-costi-trading|tasse e costi nel trading simulato]] e [[battere-il-mercato|battere il mercato (il confronto giusto)]]
- [[distorsione-del-sopravvissuto|distorsione del sopravvissuto]]
- [[giudizio-dal-vivo|giudizio dal vivo]]
