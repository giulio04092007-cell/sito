---
title: "Valutare un'app con LLM"
publish: true
description: "Perché migliorare un'app con LLM a sensazione non funziona: golden set, metriche automatiche, LLM come giudice e prevenzione dell'overfitting del prompt."
tags: [ai]
---

Migliorare un'app con LLM «a sensazione» non funziona: bisogna misurarla con i numeri.

## Il metodo
- Un **golden set**: ad esempio 20 richieste con lo strumento e gli argomenti giusti già scritti.
- **Metriche automatiche**: ha scelto lo strumento giusto? Ha passato gli argomenti giusti?
- Il ciclo: golden set → misura → guarda gli errori → cambia UNA cosa → rimisura. La modifica al prompt di sistema si tiene **solo se il numero sale**, facendo attenzione all'**overfitting del prompt**.
- **LLM come giudice** per le risposte in testo libero (ad esempio: la risposta del RAG è fedele al documento?), ma prima si **controlla il giudice** confrontandolo con i voti di una persona.
- Per un RAG si uniscono la misura del retriever (*hit@3*) e la fedeltà delle risposte.

## Collegamenti
- è la stessa disciplina della finanza quantitativa: decidere prima come si misura e non adattarsi ai dati di prova, vedi [[pre-registrazione|pre-registrazione]] e [[overfitting-e-data-leakage|overfitting e data leakage]]
- si applica a [[agenti-ai|agenti AI]] e [[rag|RAG: un LLM che risponde sui propri documenti]]
- per i modelli classici: [[metriche-dei-modelli|metriche: come si misura un modello]]
