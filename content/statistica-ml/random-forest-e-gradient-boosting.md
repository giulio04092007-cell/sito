---
title: "Random forest e gradient boosting"
publish: true
description: "Due tecniche basate su più alberi di decisione per ridurre gli errori: Random Forest con alberi indipendenti e Gradient Boosting in sequenza."
tags: [statistica-ml]
---
Sono due modi diversi di mettere insieme tanti alberi di decisione per sbagliare meno rispetto a un albero singolo.

- **Random forest** (`RandomForestClassifier`): allena tanti alberi **indipendenti** (ad esempio 200), ognuno su campioni e caratteristiche diverse, che poi **votano** insieme. In questo modo gli errori dei singoli alberi si compensano. Funziona senza dover normalizzare i dati e mette a disposizione `feature_importances_`.
- **Gradient boosting** (`HistGradientBoostingRegressor`): costruisce alberi **uno dopo l'altro**. Ogni nuovo albero cerca di correggere i **residui** (`vero − previsione`) dei precedenti, aggiungendo la correzione a piccoli passi (*learning rate*) per evitare di imparare il rumore. Aggiungere subito l'intero residuo (cioè moltiplicato per 1) farebbe imparare anche il rumore nei dati.

Nel progetto finale del corso (prevedere il prezzo delle case) sono i due approcci da confrontare con la regressione lineare.

## Collegamenti
- Si basano sull'albero singolo visto in [[knn-alberi-kmeans-svm|k-NN, alberi di decisione, K-means, SVM]].
- Il *learning rate* è lo stesso concetto di passo visto nella [[discesa-del-gradiente|discesa del gradiente]].
- Per sceglierne gli iperparametri senza imbrogliare: [[train-test-e-cross-validation|train, test e cross-validation]].
