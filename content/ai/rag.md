---
title: "RAG: un LLM che risponde sui propri documenti"
publish: true
description: "Come funziona la Retrieval-Augmented Generation (RAG) e perché è fondamentale misurare ogni passaggio, dal retriever ibrido al re-ranking."
tags: [ai]
---

*Retrieval-Augmented Generation*: prima si **cerca** nei documenti, poi l'LLM **risponde** usando solo quello che è stato trovato.

## Come funziona
1. I documenti si dividono in **pezzi**, ognuno con il suo embedding.
2. Il **retriever** cerca i 3-5 pezzi più simili alla domanda (ad esempio con `k=3`).
3. L'LLM riceve la domanda e i pezzi trovati, con l'istruzione di rispondere usando **solo** quei testi: così riesce a rispondere su informazioni che non conosceva e **inventa molto meno**. Un prompt «anti-invenzione» chiede anche di citare la sezione e di dire «non lo trovo» se l'informazione manca.

## Misurare a ogni passo
*hit@k* indica la frazione delle domande di prova per cui il pezzo giusto è tra i primi *k* risultati. Nell'esercitazione del corso che ho studiato, su un regolamento di 13 articoli e 31 paragrafi con 26 domande, si confrontano diversi retriever:

| Retriever | hit@1 | hit@3 | hit@10 |
|---|---|---|---|
| MiniLM | 0,69 | 0,88 | 0,96 |
| e5, un modello «migliore» | 0,69 | 0,88 | 0,96 |
| BM25 | 0,54 | 0,77 | 0,88 |
| ibrido e5 + BM25 | 0,73 | 0,85 | **1,00** |
| ibrido + re-ranking | **0,92** | **1,00** | 1,00 |

Quello che emerge è chiaro: un modello migliore sulla carta può non cambiare niente sui propri dati; l'**ibrido** serve a non perdere il pezzo giusto; il **re-ranking** lo porta in cima; e ogni passo va misurato.

⚠️ Documenti con dati personali non vanno caricati su ambienti cloud pubblici né inviati a servizi esterni, perché passano dai loro server.

## Collegamenti
- si basa su [[testi-e-embedding|testi in numeri: TF-IDF ed embedding]] e [[llm-e-prompt|LLM: come funzionano e come usarli da Python]]
- la fedeltà delle risposte si controlla con un LLM giudice: [[valutare-app-con-llm|valutare un'app con LLM]]
