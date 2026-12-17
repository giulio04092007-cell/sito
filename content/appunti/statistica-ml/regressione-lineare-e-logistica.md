---
title: "Regressione lineare e regressione logistica"
publish: true
description: "I due modelli di partenza del machine learning: la regressione lineare per prevedere un numero e la regressione logistica per classificare."
tags: [statistica-ml]
---
Sono i due modelli di partenza più importanti: uno prevede un numero, l'altro una categoria.

## Regressione lineare (`LinearRegression`)
- È l'estensione della retta a più caratteristiche: $\text{punteggio} = p_1 \cdot \text{ore\_studio} + p_2 \cdot \text{ore\_sonno} + \dots + \text{intercetta}$.
- `scikit-learn` trova pesi (`coef_`) e intercetta (`intercept_`) con una formula esatta.
- Ogni peso indica di quanto cambia la previsione per un'unità in più di quella colonna, **a parità di tutto il resto**.
  Attenzione: i pesi non si possono confrontare direttamente tra loro se le colonne hanno scale diverse.

## Regressione logistica (`LogisticRegression`)
- Nonostante il nome è un modello di **classificazione**: combina una retta con la funzione sigmoide.
- `predict_proba` restituisce la probabilità per ogni classe; `predict` sceglie la classe usando la soglia 0,5.
- Un singolo neurone con attivazione **sigmoide** funziona come una regressione logistica.

## Collegamenti
- Si basa su [[discesa-del-gradiente|discesa del gradiente]] e [[numpy-array-e-vettorizzazione|numPy: array e calcoli senza cicli]] (`matrice @ pesi`).
- Come si misurano i risultati: [[metriche-dei-modelli|metriche: come si misura un modello]].
- Vedi anche [[reti-neurali|reti neurali]] (una rete è fatta di tanti neuroni come questo, messi in strati).
