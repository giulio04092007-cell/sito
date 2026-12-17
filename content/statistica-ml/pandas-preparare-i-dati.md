---
title: "Pandas: preparare una tabella per un modello"
publish: true
description: "I passaggi essenziali con Pandas per pulire una tabella, gestire i valori mancanti e preparare le caratteristiche X e la risposta y."
tags: [statistica-ml]
---
Preparare i dati significa prendere una tabella "sporca" e renderla pronta per il machine learning.

**La regola d'oro**: un modello vuole solo **numeri**, **nessun buco** e le caratteristiche `X` separate dalla risposta `y`.

## Le cinque domande da farsi sempre
Prima di iniziare a pulire i dati mi chiedo sempre:
1. Quante righe ci sono?
2. Cosa rappresenta una riga?
3. Qual è la risposta da prevedere?
4. Quali colonne contengono testo?
5. Ci sono numeri impossibili?

## Gli strumenti
- **`loc` e `iloc`**: lavorano rispettivamente su etichette e posizioni; dopo un `dropna` o un filtro non danno più lo stesso risultato.
- **Buchi (`NaN`)**: si contano con `df.isna().sum()`; si possono riempire (ad esempio con la **mediana**, che non si fa influenzare dai valori estremi), togliere le righe interessate oppure lasciare fuori la colonna.
- **`map`**: sostituisce i valori usando un dizionario (es. `{"si": 1, "no": 0}`); un valore che manca nel dizionario diventa `NaN`.
- **One-hot** (`pd.get_dummies`): crea una colonna 0/1 per ogni categoria senza ordine. Scrivere 0, 1, 2 farebbe credere al modello che una categoria «valga il doppio» di un'altra.
- **Correlazione** (`corr()`): la correlazione di Pearson varia tra −1 e +1, misura solo legami lineari e **non** indica un rapporto di causa-effetto.
- **`X` e `y`**: `X` è sempre una tabella, quindi servono le doppie quadre, ad esempio `df[["ore"]]`.

## Errori tipici
- `df["c"].fillna(0)` senza riassegnare non modifica il DataFrame.
- I buchi nella colonna risposta `y` non si riempiono mai: quelle righe vanno tolte.
- Riempire con `0` senza pensarci può falsare i dati: per le ore di sonno, `0` vuol dire «non ha dormito», non «non lo so».

## Collegamenti
- Una colonna che contiene già la risposta è un caso di data leakage: [[overfitting-e-data-leakage|overfitting e data leakage]].
- La correlazione di Pearson è approfondita in [[statistica-per-il-machine-learning|statistica per il machine learning]].
