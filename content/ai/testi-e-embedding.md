---
title: "Testi in numeri: TF-IDF ed embedding"
publish: true
description: "Come trasformare le frasi in numeri per il machine learning, dai metodi basati sul conteggio come TF-IDF agli embedding che catturano il significato."
tags: [ai]
---

Per far lavorare un modello sul testo bisogna trasformare le frasi in numeri.

## Contare le parole
- **Bag of words**: conta per ogni frase quante volte compare ogni parola; l'ordine si perde.
- **TF-IDF**: il peso di una parola è alto se è frequente nella frase ma rara nelle altre (il peso è TF × IDF).
- Con `TfidfVectorizer` + `LogisticRegression` si fa la *sentiment analysis* (classificare recensioni positive o negative).
- Regola: sui testi di allenamento si usa `fit_transform`, sui testi nuovi solo `transform`, come con lo scaler.
- **Limiti**: non capisce «non male», l'ironia o frasi mai viste, e non riconosce i sinonimi (ad esempio «prof» e «professore»).
- **Pregi** rispetto a un LLM via API: 1 millisecondo invece di 1 secondo, costo zero, funziona offline e i dati restano locali. Nella pratica si usano tutti e due.

## Il significato: gli embedding
- Un **embedding** è un vettore (es. 768 numeri) che rappresenta il **significato** di una parola o frase; si ottiene da una rete neurale allenata su miliardi di frasi.
- Parole usate negli stessi contesti hanno significati simili e finiscono vicine; l'esempio classico è `re − uomo + donna ≈ regina`.
- **Similarità del coseno**: misura quanto due vettori puntano nella stessa direzione (va da −1 a 1: 1 = stessa direzione, molto simili; 0 = niente in comune; −1 = direzioni opposte), senza contare la lunghezza. È un prodotto scalare diviso le due lunghezze.

Nell'esempio del corso, su 12 domande scritte con parole diverse dal testo, gli embedding hanno trovato il pezzo giusto tra i primi 3 risultati in **12 su 12** casi, mentre TF-IDF in **7 su 12**.

## Collegamenti
- sono il motore della ricerca nel [[rag|RAG: un LLM che risponde sui propri documenti]]
- si basa su [[reti-neurali|reti neurali]] e sul prodotto scalare di [[numpy-array-e-vettorizzazione|numPy: array e calcoli senza cicli]]
