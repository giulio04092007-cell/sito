---
title: "Train, test e cross-validation"
publish: true
description: "Il procedimento in sei passi per dividere i dati, usare le pipeline senza imbrogliare e valutare i modelli con la cross-validation."
tags: [statistica-ml]
---
Per sapere se un modello funziona **davvero** su casi nuovi bisogna dividere i dati con metodo.

## Il procedimento da ricordare
1. Dividi train e test **subito**, e il test non lo tocchi più.
2. Scegli **prima** la misura giusta per il problema (accuratezza, richiamo, MAE...).
3. Calcola la **baseline**.
4. Costruisci una pipeline con scaler + modello.
5. Confronta modelli e iperparametri con la **cross-validation** sul train (`GridSearchCV`), usando quella misura.
6. **Una volta sola**, alla fine: misura sul test.

## Gli strumenti
- **`train_test_split`**: ad esempio 80% train e 20% test; `random_state` fissa il seme; `stratify=y` mantiene le stesse percentuali di ogni classe.
- **Pipeline** (`make_pipeline`): unisce `SimpleImputer` + `StandardScaler` + modello, così medie, deviazioni standard e mediane vengono calcolate **solo sul train**.
  `StandardScaler` serve ai modelli basati su distanze o discesa del gradiente (k-NN, SVM, logistica, reti neurali), non agli alberi; nel dubbio, normalizzare di solito aiuta.
- **Cross-validation** (`cross_val_score`): divide il train in 5 pezzi, allena su 4 e misura sul 5° a rotazione; alla fine restituisce la **media dei 5 punteggi** e permette di vedere quanto variano, mentre il test resta «chiuso nel cassetto».
- **`TimeSeriesSplit`**: per dati che hanno una data, si procede sempre dal passato verso il futuro. `train_test_split` o `KFold(shuffle=True)` allenerebbero sul futuro per prevedere il passato.
- **`GridSearchCV`**: prova tutte le combinazioni di iperparametri in cross-validation (nella pipeline si indicano come `nomepasso__parametro`) e restituisce `best_params_`, `best_score_` e `best_estimator_`.

Attenzione: `scoring="neg_mean_absolute_error"` restituisce il MAE **con il segno meno**, quindi va riportato positivo per leggerlo.

## Collegamenti
- L'idea del test chiuso nel cassetto è la stessa della [[cassaforte-fuori-campione|cassaforte (prova fuori campione)]] nei test sui mercati, e per i dati finanziari con una data vale la stessa regola temporale di `TimeSeriesSplit`.
- Cosa succede se non si separano i dati correttamente: [[overfitting-e-data-leakage|overfitting e data leakage]].
- Cosa misurare: [[metriche-dei-modelli|metriche: come si misura un modello]].
