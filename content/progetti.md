---
title: Progetti
publish: true
tags: [progetti]
description: "Il laboratorio quant simulato con i risultati veri, anche negativi, e il percorso di studio in machine learning e AI."
---

## 📈 Laboratorio quant (simulato)

> [!warning] Solo simulazioni
> Niente soldi veri: simulazioni sul passato (*backtest*) e portafogli finti seguiti nel tempo. Non è un consiglio di investimento.

**La domanda.** Una strategia di investimento costruita da uno studente con dati gratuiti può battere il semplice "compra e tieni il mercato", al netto di costi e tasse italiane?

**Il metodo.** La parte più importante non è cercare la strategia vincente, ma **non farsi ingannare**:

1. ogni idea viene [[pre-registrazione|pre-registrata]]: regole e soglia di successo scritte prima del test;
2. una parte dei dati resta chiusa nella [[cassaforte-fuori-campione|cassaforte]] e si apre una sola volta, alla fine;
3. quando si provano tante varianti si usa lo [[sharpe-deflazionato|Sharpe deflazionato]], che tiene conto della fortuna;
4. si contano [[tasse-e-costi-trading|costi e tasse italiane]] e si correggono le distorsioni note, come la [[distorsione-del-sopravvissuto|distorsione del sopravvissuto]];
5. il giudizio finale arriva solo [[giudizio-dal-vivo|dal vivo]], dopo 2-3 anni.

**I risultati, onesti.**

- Delle **42 pre-registrazioni**, 14 erano prove di rendimento: **13 bocciate**, **1 passata** di pochissimo (circa +0,1 punti, con una perdita massima peggiore). Le altre erano regole del laboratorio, misure o prove ancora in corso dal vivo.
- Il primo modello sembrava battere il mercato del **5,7% l'anno**: era tutto un errore, perché contava solo le aziende sopravvissute. Anche la strategia migliore, corretta allo stesso modo, batte il mercato di appena **0,4 punti** circa.
- Con costi e tasse, le strategie più "attive" rendono quasi sempre **meno** del semplice comprare e tenere il mercato.
- Dal 2019, con dati più puliti, due delle tre strategie principali stanno **sotto il mercato**.
- Una variante aveva **+42,7%** nella fase di sviluppo; aperta la cassaforte rendeva +14,9% l'anno ma con un **crollo massimo del −80%**: bocciata.

**Cosa ho imparato.** Battere il mercato è difficile davvero, i vantaggi grandi sono quasi sempre errori, e un buon metodo serve soprattutto a fermare le illusioni. Dettagli: [[lezioni-del-quant|le lezioni in 8 punti]] e [[strategie-campioni|le strategie e i loro numeri]].

**Strumenti.** Python (pandas, NumPy), dati di mercato gratuiti, Git. Il codice per ora è in un repository privato.

## 🤖 Percorso di studio: machine learning e AI

Mi sto preparando al corso *Python, AI & Machine Learning* di EPICODE con un percorso di 13 moduli: dalle basi (NumPy, pandas, statistica) al machine learning con scikit-learn, fino a reti neurali, LLM e RAG. Il progetto finale è un modello per prevedere il prezzo delle case.

Gli appunti che ne escono sono in [[statistica-ml/index|Statistica e machine learning]] e [[ai/index|AI e LLM]].

## 🧠 Il secondo cervello

Tengo tutto quello che studio in una wiki personale di file Markdown, letta con Obsidian e scritta con l'aiuto di assistenti AI. Questo sito ([Quartz](https://quartz.jzhao.xyz)) ne è la parte pubblica: solo le pagine che scelgo io.
