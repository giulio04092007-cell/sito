---
title: "NumPy: array e calcoli senza cicli"
publish: true
description: "Come usare gli array di NumPy per fare calcoli su molti numeri insieme senza scrivere cicli, dalla normalizzazione al prodotto scalare."
tags: [statistica-ml]
---
NumPy permette di fare calcoli su tanti numeri tutti insieme: si scrive l'operazione una volta sola e vale per ogni elemento.

## Le idee principali
- **Array** (`np.array`): contengono numeri tutti dello stesso tipo e permettono di lavorare elemento per elemento.
- **Seme** (`default_rng(42)`): usando lo stesso seme si ottengono gli stessi numeri "casuali", così i risultati si possono riprodurre.
- **`argmax`**: indica *dove* si trova il massimo. Nell'intelligenza artificiale la risposta di un classificatore è proprio l'`argmax` delle probabilità.
- **Maschere**: un confronto come `voti >= 25` restituisce `True`/`False`; `voti[maschera]` tiene i valori `True`, mentre `maschera.sum()` li conta.
- **Matrici e `axis`**: ogni riga rappresenta un esempio e ogni colonna una caratteristica. Una regola pratica che ho imparato è: **«l'axis che scrivi è quello che sparisce»** — ad esempio `axis=0` dà un numero per ogni colonna.
- **Broadcasting e normalizzazione**: `(m - m.mean(axis=0)) / m.std(axis=0)` porta ogni colonna a media 0 e deviazione standard 1.
- **Prodotto scalare** (`@`): moltiplica per i pesi e somma; `matrice @ pesi` dà una previsione per riga, come nella regressione lineare. In pratica, allenare un modello significa trovare i pesi giusti.

## Errori tipici da evitare
- Scrivere `a * 2` non modifica `a`: serve riassegnare con `a = a * 2`.
- `(a > 8).mean()` calcola la *frazione* di elementi sopra 8, mentre `a[a > 8].mean()` calcola la *media* di quelli sopra 8.
- Nelle maschere si usa `&` e non `and`, mettendo le parentesi attorno alle condizioni.
- `*` moltiplica elemento per elemento, mentre `@` moltiplica e somma (prodotto scalare).

## Collegamenti
- La normalizzazione torna in [[statistica-per-il-machine-learning|statistica per il machine learning]] (il punteggio z) e in [[train-test-e-cross-validation|train, test e cross-validation]] (`StandardScaler`).
- Il prodotto `matrice @ pesi` è la base di [[regressione-lineare-e-logistica|regressione lineare e regressione logistica]] e del neurone in [[reti-neurali|reti neurali]].
