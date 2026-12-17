---
title: "k-NN, alberi di decisione, K-means, SVM"
publish: true
description: "Panoramica di quattro modelli classici di machine learning: k-NN, alberi di decisione, K-means e SVM, con i loro errori tipici."
tags: [statistica-ml]
---
Qui riassumo altri quattro modelli classici di machine learning, come funzionano e cosa li fa sbagliare.

| Modello | Come funziona | Attenzione |
|---|---|---|
| **k-NN** (`KNeighborsClassifier`) | Non impara formule: guarda i `k` esempi più vicini e vince la maggioranza | `k = 1` porta a overfitting; `k` troppo grande porta a underfitting |
| **Albero di decisione** | Pone domande sì/no; a ogni passo sceglie quella che lascia i gruppi più puri; si legge con `export_text` | `max_depth` troppo grande crea una regola per ogni singolo esempio |
| **K-means** (`KMeans`) | Non supervisionato: fissa `k` centri, assegna ogni punto al più vicino, sposta i centri nella media e ripete | I numeri dei gruppi sono assegnati a caso: si confrontano con `pd.crosstab`, non con `==` |
| **SVM** (`SVC`) | Separa due gruppi cercando la «strada» più larga possibile tra loro | |

In K-means, il parametro `n_init=10` fa riprovare l'algoritmo 10 volte partendo da centri diversi e tiene il risultato migliore.

## Collegamenti
- La diagnosi train/test di overfitting e underfitting: [[overfitting-e-data-leakage|overfitting e data leakage]].
- k-NN e SVM usano le distanze, quindi i dati vanno normalizzati: [[train-test-e-cross-validation|train, test e cross-validation]].
- Molti alberi usati insieme: [[random-forest-e-gradient-boosting|random forest e gradient boosting]].
