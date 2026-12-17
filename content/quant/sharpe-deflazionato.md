---
title: "Sharpe deflazionato (DSR) e PBO"
publish: true
description: "Due misure per stimare se il risultato di una simulazione è merito o fortuna, tenendo conto del numero di tentativi."
tags: [quant]
---

> [!warning] Solo simulazioni
> Sono esperimenti di statistica su dati passati e portafogli finti, non consigli di investimento: i risultati passati non dicono niente su quelli futuri.

Sono due misure statistiche che uso per capire se un buon risultato in simulazione può essere solo **fortuna**, tenendo conto di quante regole sono state provate.

- **DSR** (Deflated Sharpe Ratio, López de Prado): stima la probabilità che lo Sharpe Ratio sia reale dopo aver "scontato" il numero di tentativi N. La soglia che uso è **DSR ≥ 0,95**.
- **PBO** (probabilità di sovra-adattamento, metodo CSCV): misura quanto spesso la regola migliore nello sviluppo diventa mediocre fuori campione. Più è basso, meglio è (anche se una variante precedente aveva PBO 0,04 ed è poi stata comunque bocciata in cassaforte).

## Come li uso negli esperimenti
- Promozione dal laboratorio di varianti: eccesso di rendimento > 0 dopo 252 giorni **e** DSR ≥ 0,95, calcolato con N uguale a tutte le varianti mai create.
- Registro anti-fortuna: ogni prova sul passato aumenta N, e ho fissato posti limitati (6 per ogni strategia campione, 12 in tutto all'anno).

## Collegamenti
- Si basa su [[pre-registrazione]]
- Vedi anche [[cassaforte-fuori-campione]]
