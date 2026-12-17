---
title: "Reti neurali"
publish: true
description: "Come funziona una rete neurale artificiale: dal singolo neurone alle funzioni di attivazione, alla backpropagation e alle CNN per le immagini."
tags: [ai]
---
Una rete neurale è formata da tanti neuroni disposti in strati: ognuno esegue un conto semplice, ma insieme riescono a imparare forme complicate.

## Il neurone
- Moltiplica ogni entrata per un **peso**, somma un **bias** e passa il risultato in una funzione di attivazione: $z = x_1 \cdot w_1 + x_2 \cdot w_2 + b$.
- I pesi indicano quanto conta ogni entrata, il bias quanto è difficile «accendere» il neurone.
- **Un neurone singolo con attivazione sigmoide equivale a una regressione logistica**.
- Un neurone da solo **non** riesce a imparare la funzione XOR: può tracciare solo una retta, e lo XOR non si separa con una retta. Serve almeno uno **strato nascosto**.

## Funzioni di attivazione
Senza funzioni di attivazione, tanti strati in fila si ridurrebbero a una serie di moltiplicazioni, cioè ancora a una retta: è la **non linearità** che permette di imparare forme complicate.

| Funzione | Dove si usa |
|---|---|
| sigmoide $\frac{1}{1 + e^{-z}}$ | uscita di un problema sì/no |
| tanh (tra −1 e 1) | strati nascosti, reti piccole |
| **ReLU** $\max(0, z)$ | strati nascosti: **la più usata oggi** |
| softmax $\frac{e^z}{\sum e^z}$ | uscita con più classi: probabilità che sommano a 1 |

La ReLU prevale perché è velocissima da calcolare e la sua derivata è semplicissima: vale 0 oppure 1.

**Contare i parametri**: i parametri di uno strato sono **entrate × neuroni + neuroni** (un peso per ogni collegamento più un bias per ogni neurone). Ad esempio, 3 entrate → 4 neuroni fanno 16 parametri; poi 4 → 1 uscita fanno 5 parametri; in totale 21.

## Come impara: quattro passi ripetuti
1. **forward**: la rete calcola la previsione;
2. **loss**: misura l'errore;
3. **backpropagation**: calcola la derivata dell'errore rispetto a ogni peso, partendo dall'uscita, grazie alla regola della catena;
4. **aggiornamento**: applica un passo di [[discesa-del-gradiente|discesa del gradiente]] a ogni peso.

In questo ciclo, un'**epoca** è un giro completo su tutti i dati, un **batch** è un gruppetto di dati elaborato insieme (ad esempio 32) e il **learning rate** è la lunghezza del passo.

## Immagini: le CNN
Invece di srotolare l'immagine in un'unica riga (perdendo l'informazione su quali pixel sono vicini), le reti convoluzionali (CNN) fanno scorrere piccoli filtri 3×3 che riconoscono bordi e angoli; gli strati successivi li combinano in forme più complesse. In Keras si costruiscono con `Conv2D`, `MaxPooling2D` e `Dropout`, seguendo lo schema `Sequential` → `compile` → `fit` → `evaluate`.
Sul dataset MNIST (70.000 cifre 28×28), una rete normale arriva a circa **97%**, mentre una CNN raggiunge circa **98,5-99%**, dimezzando gli errori con un terzo dei parametri.
Le **GPU** eseguono in parallelo i miliardi di prodotti scalari richiesti e per questi esperimenti si possono usare anche gratuitamente su Google Colab.

## Collegamenti
- Si basano su [[regressione-lineare-e-logistica|regressione lineare e regressione logistica]] e [[discesa-del-gradiente|discesa del gradiente]].
- Le curve di allenamento e il `Dropout` contro l'overfitting: [[overfitting-e-data-leakage|overfitting e data leakage]].
- Le reti allenate su miliardi di frasi portano a [[testi-e-embedding|testi in numeri: TF-IDF ed embedding]] e agli [[llm-e-prompt|LLM: come funzionano e come usarli da Python]].
