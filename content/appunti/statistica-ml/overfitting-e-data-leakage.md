---
title: "Overfitting e data leakage"
publish: true
description: "Come riconoscere e prevenire overfitting e data leakage, due errori silenziosi che falsano i risultati sia nel machine learning sia nei test sui mercati."
tags: [statistica-ml]
---
Sono due errori che **non danno nessun messaggio di errore**: il codice gira senza intoppi e il numero finale sembra ottimo, ma è falso.

- **Overfitting** (sovra-adattamento): il modello impara **a memoria** i dati di allenamento invece della regola generale. Va benissimo sui dati che ha già visto, ma male su quelli nuovi.
- **Data leakage** (fuga di dati): il modello ha "visto" per sbaglio informazioni provenienti dai dati di prova (o dal futuro), quindi appare precisissimo.

## Come si riconosce l'overfitting
| Situazione | Train | Test | Come uno studente che… |
|---|---|---|---|
| **overfitting** | altissimo | molto più basso | impara a memoria gli esercizi svolti, e all'esame si perde |
| **underfitting** | basso | basso | ha studiato troppo poco |
| **giusto** | alto | poco sotto | ha capito il metodo |

Bisogna guardare sempre i due numeri insieme. Le cause tipiche sono modelli troppo flessibili, come k-NN con `k = 1` o alberi di decisione senza limite di profondità (`max_depth=None`).
I rimedi principali sono **semplificare il modello e usare più dati**, usare un *learning rate* piccolo nel gradient boosting ([[random-forest-e-gradient-boosting|random forest e gradient boosting]]) o il `Dropout` nelle [[reti-neurali|reti neurali]], dove le **curve di allenamento** aiutano proprio a riconoscere l'overfitting.

## Come entra il data leakage
- Una colonna che **contiene già la risposta** o è calcolata a partire da essa (ad esempio il prezzo al m² quando si vuole prevedere il prezzo totale). La domanda che smaschera queste «spie» è: **«nel momento in cui userò il modello, questo dato ce l'ho già?»**.
- Normalizzare o riempire i buchi su **tutti** i dati prima di dividere train e test: nel calcolo delle medie o mediane finisce anche il test. Il rimedio è usare una pipeline.
- Scegliere gli iperparametri guardando il risultato sul test: la valutazione finale diventa troppo ottimista.
- Mescolare a caso dati che hanno una data: si finisce per allenare sul futuro per prevedere il passato; in questi casi serve `TimeSeriesSplit`.

Anche con i modelli linguistici (LLM) esiste un problema simile: migliorare il prompt iterando sempre sullo stesso set di test porta all'**overfitting del prompt**.

## Come ci si difende
La difesa principale è dividere i dati in **addestramento** (dove il modello impara) e **prova** (dati mai visti, usati una volta sola alla fine). Il procedimento completo in 6 passi è descritto in [[train-test-e-cross-validation|train, test e cross-validation]].

## Il parallelo con le simulazioni sui mercati
Nei miei esperimenti di trading quantitativo ho ritrovato **la stessa identica idea**:
- tenere i dati di prova chiusi = [[cassaforte-fuori-campione|cassaforte (prova fuori campione)]];
- non scegliere la regola guardando il risultato = [[pre-registrazione|pre-registrazione]];
- contare quanti tentativi sono stati fatti = [[sharpe-deflazionato|sharpe deflazionato (DSR) e PBO]].

Un esempio reale dalle mie simulazioni: una strategia che in fase di sviluppo mostrava un rendimento del +42,7% ha poi subito una perdita del −80% una volta testata nella cassaforte fuori campione.

## Collegamenti
- Come difendersi: [[train-test-e-cross-validation|train, test e cross-validation]] e l'uso della baseline in [[metriche-dei-modelli|metriche: come si misura un modello]].
- Vedi anche [[pandas-preparare-i-dati|pandas: preparare una tabella per un modello]] e [[valutare-app-con-llm|valutare un'app con LLM]].
