---
title: Laboratorio quant
publish: true
tags: [portfolio-1]
description: "Caso di studio: un laboratorio Python che prova strategie di investimento in simulazione, con pre-registrazione, cassaforte e risultati onesti."
---

[[en/quant-lab|🇬🇧 English]]

> [!warning] Solo simulazioni
> Niente soldi veri: simulazioni sul passato (*backtest*) e portafogli simulati seguiti nel tempo. Non è un consiglio di investimento.

## Il problema

Una strategia di investimento costruita da uno studente, con dati gratuiti, può battere il semplice "compra e tieni il mercato", **al netto di costi e tasse italiane**?

La difficoltà vera non è trovare una strategia che funzioni sul passato: è facilissimo. È capire se funziona **davvero** o se è solo fortuna e adattamento ai dati.

## Il metodo

| Regola | A cosa serve |
|---|---|
| [[pre-registrazione\|Pre-registrazione]] | regole e soglia di successo scritte e salvate con Git **prima** del test: niente ritocchi a posteriori |
| [[cassaforte-fuori-campione\|Cassaforte]] | gli ultimi anni di dati restano chiusi e si aprono **una sola volta**, alla fine |
| [[sharpe-deflazionato\|Sharpe deflazionato]] | quando si provano tante varianti, alza l'asticella per tenere conto della fortuna |
| [[distorsione-del-sopravvissuto\|Correzione dei sopravvissuti]] | usa le aziende che c'erano davvero all'epoca, non solo quelle arrivate a oggi |
| [[tasse-e-costi-trading\|Costi e tasse italiane]] | commissioni, tasse sui guadagni e bollo, come per un risparmiatore vero |

## I risultati

### 1. Una strategia perfetta sul passato può essere un disastro

![Variante C10: +42,7% l'anno in sviluppo, perdita massima −80% nella cassaforte](immagini/cassaforte.svg)

La variante "C10" sceglieva ogni mese lo strumento migliore degli ultimi 12 mesi tra azioni del mondo e oro, e dal 2014 (quando iniziano i dati in euro) anche bitcoin. Nello sviluppo (2006-2017) rendeva **+42,7% l'anno** e superava anche lo Sharpe deflazionato. Aperta la cassaforte (2018-2026) rendeva +14,9% l'anno contro il +10,2% del mercato, ma con una **perdita massima del −80%** dal picco: bocciata, perché il rischio era fuori da ogni soglia. Senza la cassaforte l'avrei promossa.

| | C10 sviluppo | Mercato sviluppo | C10 cassaforte | Mercato cassaforte |
|---|---|---|---|---|
| Rendimento annuo | **+42,7%** | +4,1% | +14,9% | +10,2% |
| Perdita massima | −36% | −53% | **−80%** | −34% |
| Sharpe | 1,10 | 0,46 | **0,58** | 0,92 |

Il segnale d'allarme c'era: dal 2006 al 2015 C10 aveva triplicato il capitale; nel solo 2016-17, tutta in bitcoin, lo ha moltiplicato per 31. I test contro la fortuna erano superati (Sharpe deflazionato 0,997 su 13 varianti, probabilità di sovra-adattamento 3,6%), ma non misurano quanto un risultato dipende da un solo strumento. Nella cassaforte rendeva di più del mercato, ma con un rischio molto più alto: lo Sharpe è sceso sotto quello del mercato.

### 2. Il vantaggio "facile" era un errore nei dati

![Quanto gonfiava i backtest usare solo le aziende sopravvissute, anno per anno](immagini/sopravvissuti.svg)

Il primo modello sembrava battere il mercato del **5,7% l'anno**. Era tutto un errore: usava solo le aziende quotate oggi, cioè quelle sopravvissute. Misurato su tutto l'insieme delle azioni, l'errore gonfia i risultati in media di **1,1 punti l'anno** dal 2010; un modello che sceglie proprio le aziende andate meglio lo amplifica molto di più. Rifatto il test con le aziende che esistevano davvero all'epoca, il vantaggio del modello è sparito del tutto; quello della strategia migliore è sceso a circa **0,4 punti**.

### 3. Quasi tutte le idee vengono bocciate

![Esito delle 42 pre-registrazioni](immagini/preregistrazioni.svg)

Delle 42 pre-registrazioni, 16 erano prove di rendimento: **13 bocciate, 3 passate**: un'idea nuova che migliorava una strategia di circa 0,1 punti, un filtro sui bilanci entrato nella strategia fondamentale e una prova di robustezza superata. Le altre erano regole del laboratorio, misure o prove ancora in corso dal vivo.

## Dati e limiti

| | |
|---|---|
| **Azioni USA** | S&P 500 *storico*: 1.209 titoli, compresi quelli usciti dall'indice. Il primo modello usava le 134 aziende di oggi, e da lì è nato l'errore dei sopravvissuti |
| **Altri strumenti** | azioni del mondo, oro e bitcoin (dati in euro dal 2014) |
| **Periodi** | sviluppo 2006-2017, cassaforte 2018-2026 |
| **Fonti** | Yahoo Finance (prezzi), FRED (tassi e macro), SEC (bilanci): tutte gratuite |
| **Controlli** | decine di test automatici, tra cui uno che blocca ogni modifica alle soglie fisse delle pre-registrazioni |

**Cosa questo progetto non dimostra:**
- **Dati incompleti**: Yahoo ha i prezzi solo del 66% delle aziende che erano nell'S&P 500 nel 2010 (98% nel 2025). Per questo i risultati sulle azioni USA contano davvero solo dal 2019, il primo anno con copertura almeno dell'85%.
- **Europa**: il risultato sulle azioni europee usa 60 aziende di oggi, quindi ha lo stesso errore dei sopravvissuti e non lo considero valido.
- **Niente soldi veri**: le strategie migliori sono seguite dal vivo solo in simulazione, da poche settimane. Servono 2-3 anni per un giudizio.
- **Codice scritto con l'AI**: gran parte del codice l'hanno scritto assistenti AI. Per questo ogni risultato deve passare dai test automatici e dalle soglie fissate prima nella pre-registrazione.

## Cosa ho imparato

1. **Battere il mercato è difficile davvero**: costi e tasse italiane mangiano quasi tutto il vantaggio del trading attivo.
2. **I vantaggi grandi sono quasi sempre errori**: sopravvissuti, troppe prove, dati che "vedono il futuro".
3. **Il metodo serve a fermare le illusioni**, non a trovare la strategia vincente.
4. **Il giudizio vero arriva solo [[giudizio-dal-vivo|dal vivo]]**: le strategie migliori ora sono seguite in simulazione, e servono 2-3 anni.

Tutti i dettagli: [[lezioni-del-quant|le lezioni in 8 punti]] e [[strategie-campioni|le strategie e i loro numeri]].

## Strumenti

**Python** (pandas, NumPy, SciPy, matplotlib) · dati di mercato gratuiti (Yahoo Finance, FRED, SEC) · **Git** per le pre-registrazioni · assistenti AI per scrivere il codice. Il codice per ora è in un repository privato.
