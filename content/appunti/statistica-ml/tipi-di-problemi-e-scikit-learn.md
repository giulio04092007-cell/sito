---
title: "Tipi di problemi e lo schema di scikit-learn"
publish: true
description: "Come distinguere clustering, regressione e classificazione e usare lo schema fisso di scikit-learn per allenare e valutare un modello."
tags: [statistica-ml]
---
Prima di scegliere un modello bisogna capire che tipo di problema si ha davanti.

## Riconoscere il problema
1. Ho le risposte giuste nei dati passati? **No** → *clustering* (apprendimento non supervisionato). **Sì** → passo al punto 2.
2. La risposta è una quantità (ha senso dire «ho sbagliato di 3»)? **Sì** → *regressione*. **No**, è un'etichetta → *classificazione*.

Un esempio trappola: riconoscere una cifra scritta a mano è **classificazione**, perché rispondere 8 invece di 7 non significa «sbagliare di poco».

## Il vocabolario
- *feature* = una colonna di `X`;
- *target* o *label* = la risposta `y`;
- *training* = allenamento del modello;
- *prediction* = previsione su dati nuovi;
- *iperparametro* = scelta fatta prima di allenare (ad esempio il passo o il `k` del k-NN).

## Lo schema, uguale per ogni modello
```python
modello = LinearRegression()          # 1. scegli il modello
modello.fit(X_train, y_train)         # 2. allena
previsti = modello.predict(X_test)    # 3. prevedi
modello.score(X_test, y_test)         # 4. misura
```
Attenzione a `train_test_split`: restituisce sempre nell'ordine **`X_train, X_test, y_train, y_test`**. Sbagliare l'ordine delle variabili è l'errore più frequente.

## Collegamenti
- I modelli principali: [[regressione-lineare-e-logistica|regressione lineare e regressione logistica]], [[knn-alberi-kmeans-svm|k-NN, alberi di decisione, K-means, SVM]], [[random-forest-e-gradient-boosting|random forest e gradient boosting]].
- Come dividere i dati e misurare i risultati: [[train-test-e-cross-validation|train, test e cross-validation]], [[metriche-dei-modelli|metriche: come si misura un modello]].
