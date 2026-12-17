---
title: "Discesa del gradiente"
publish: true
description: "Come fa un modello a imparare: l'idea della discesa del gradiente, il ruolo del learning rate, le derivate parziali e gli errori comuni."
tags: [statistica-ml]
---
La discesa del gradiente è il modo in cui un modello "impara": aggiusta i parametri un passo alla volta nella direzione che fa scendere l'errore.

## L'idea
- La **derivata** misura la pendenza. Ripetendo $x_{\text{nuovo}} = x - \text{passo} \cdot f'(x)$, il valore di $x$ scende verso il minimo.
- Il **passo** (*learning rate*) decide quanto sono lunghi i salti a ogni aggiornamento.
- Con due parametri (ad esempio la retta $\text{punteggio} = m \cdot \text{ore} + q$) si usano le **derivate parziali**: si deriva rispetto a un parametro tenendo fermo l'altro e si aggiornano insieme:
  $\frac{\partial \text{MSE}}{\partial m} = \frac{2}{n} \sum (\hat{y}_i - y_i) x_i$ e $\frac{\partial \text{MSE}}{\partial q} = \frac{2}{n} \sum (\hat{y}_i - y_i)$.
- La **sigmoide** $\sigma(z) = \frac{1}{1 + e^{-z}}$ schiaccia ogni numero tra 0 e 1: retta più sigmoide formano la regressione logistica, che coincide con il funzionamento del singolo neurone.

## Errori tipici
- Usare `+` al posto di `−` nell'aggiornamento: si sale la collina dell'errore e i numeri esplodono.
- Scegliere un passo troppo grande: si salta oltre il minimo e compaiono valori `inf` o `nan`. Il primo rimedio è dividere il passo per 10.
- Scrivere l'errore come `vero − previsto` invece di `previsto − vero` nelle derivate: la discesa si inverte e sale.

## Dove torna
Nelle reti neurali ogni passo di allenamento si conclude proprio con un passo di discesa del gradiente applicato a ogni peso.

## Collegamenti
- Si basa sul concetto di MSE visto in [[statistica-per-il-machine-learning|statistica per il machine learning]].
- Vedi anche [[reti-neurali|reti neurali]] (backpropagation) e [[random-forest-e-gradient-boosting|random forest e gradient boosting]] (anche il boosting usa un learning rate).
