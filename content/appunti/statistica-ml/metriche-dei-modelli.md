---
title: "Metriche: come si misura un modello"
publish: true
description: "Come scegliere la metrica giusta per valutare un modello tra baseline, MAE, MSE, R², matrice di confusione, precisione, richiamo, ROC-AUC e PR-AUC."
tags: [statistica-ml]
---
La metrica giusta dipende dal problema: quando le classi sono sbilanciate o gli errori non hanno tutti lo stesso peso, l'accuratezza da sola **mente**.

## Prima di tutto: la baseline
È un modello «stupido» che non guarda le caratteristiche (`DummyClassifier` prevede sempre la classe più frequente; `DummyRegressor` prevede sempre la media).
Se il modello che ho allenato non batte nettamente la baseline, significa che non ha imparato niente.

## Regressione (prevedere un numero)
- **MAE**: errore medio assoluto, espresso nella stessa unità della variabile da prevedere (ad esempio euro sul prezzo delle case).
- **MSE**: media degli errori al quadrato, che fa pesare di più gli errori grandi.
- **R²**: frazione della variabilità spiegata dal modello (1 = perfetto, 0 = equivale a prevedere sempre la media; sui dati di test può anche essere negativo, cioè peggio della media).

## Classificazione (prevedere una categoria)
- **Matrice di confusione**: raccoglie veri negativi (VN), falsi positivi (FP, falsi allarmi), falsi negativi (FN, ad esempio un malato mandato a casa) e veri positivi (VP).
  Per ricordarli facilmente: «la seconda parola è quello che ha detto il modello, la prima dice se aveva ragione».
- **Precisione** = $\text{VP} / (\text{VP} + \text{FP})$: «di quelli che segnalo, quanti sono giusti?»
- **Richiamo** = $\text{VP} / (\text{VP} + \text{FN})$: «di quelli che dovevo trovare, quanti ne ho trovati?»
- **F1**: la media armonica tra precisione e richiamo (è bassa se anche solo una delle due è bassa).

Quale misura conti di più dipende dal contesto: per la **diagnosi di un tumore** conta il **richiamo** (meglio un esame in più che un malato mandato a casa); per un **filtro anti-spam** conta la **precisione** (meglio una mail di spam che passa rispetto a una mail importante persa).

Un esempio concreto su 100 persone: 8 VP, 4 FP, 2 FN (e quindi 86 VN) danno precisione 0,67, richiamo 0,80 e un'accuratezza di 0,94 che sembra ottima, ma in realtà nasconde 2 malati persi.

## Soglia e curve
- `predict` assegna la classe 1 se la probabilità è almeno 0,5, ma la soglia si può scegliere: **abbassandola** si trovano più positivi (più richiamo) al prezzo di più falsi allarmi. **Scegliere la soglia è una decisione umana**: in medicina conviene bassa, per lo spam alta.
- **ROC-AUC**: presi a caso un positivo e un negativo, con che probabilità il modello assegna il punteggio più alto al positivo? 1 = sempre, 0,5 = tira a caso.
- **PR-AUC**: la precisione media al variare della soglia; 1 = perfetto, chi tira a caso ottiene circa la frazione dei positivi.
- Entrambe valutano le **probabilità** senza fissare una soglia: vanno quindi passate le probabilità previste, non le classi.

## Collegamenti
- Precisione = $P(\text{malato} \mid \text{segnalato})$ e richiamo = $P(\text{segnalato} \mid \text{malato})$: [[statistica-per-il-machine-learning|statistica per il machine learning]].
- Come calcolarle senza imbrogliare: [[train-test-e-cross-validation|train, test e cross-validation]].
- Per le applicazioni basate su LLM si valuta in modo diverso: [[valutare-app-con-llm|valutare un'app con LLM]].
