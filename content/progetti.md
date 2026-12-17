---
title: Progetti
publish: true
description: Un laboratorio quant simulato con risultati onesti, la preparazione al corso AI di EPICODE e il secondo cervello.
---

Tre progetti che porto avanti mentre studio. Nessuno è finito: sono laboratori in cui imparo.

## 📈 Laboratorio quant (simulato)

Un insieme di script Python che prova strategie di investimento **solo sulla carta**: niente soldi veri, solo simulazioni sul passato (*backtest*) e portafogli finti seguiti nel tempo.

La parte che mi interessa di più non è "trovare la strategia vincente" ma **non farsi ingannare dai numeri**. Per questo:

- ogni idea viene **pre-registrata** prima del test: regole e soglia di successo scritte prima di vedere i risultati;
- una parte dei dati resta chiusa in una **"cassaforte"** e si apre una sola volta, alla fine;
- si contano costi di transazione e tasse italiane, e si correggono le distorsioni note (per esempio la *distorsione del sopravvissuto*).

> [!warning] I risultati, onesti
> - In **42 pre-registrazioni**, le idee che provavano a battere il mercato sono state **bocciate 13 volte** e promosse **una volta sola**, di pochissimo (circa +0,1 punti, con una perdita massima peggiore).
> - Il primo modello sembrava battere il mercato del **5,7% l'anno**: era tutto un errore (contava solo le aziende sopravvissute). E anche la strategia migliore, corretta allo stesso modo, batte il mercato di appena **0,4 punti** circa.
> - Con costi e tasse, le strategie più "attive" rendono quasi sempre **meno** del semplice comprare e tenere il mercato.
> - Dal 2019, con dati più puliti, due delle tre strategie principali stanno **sotto il mercato**.
> - Una variante aveva **+42,7%** nella fase di sviluppo e ha **perso l'80%** quando è stata aperta la cassaforte.
>
> La lezione per ora: **battere il mercato è difficile davvero**, e il metodo serve soprattutto a fermare le illusioni. Il giudizio vero arriva solo seguendo le strategie dal vivo per 2-3 anni.

Per approfondire: la sintesi in [[lezioni-del-quant|Le lezioni del quant]], il metodo in [[pre-registrazione]], [[cassaforte-fuori-campione]], [[distorsione-del-sopravvissuto]] e [[sharpe-deflazionato]], le strategie in [[strategie-campioni]]. Tutte le pagine: [[quant/index|Metodo quant]].

Non è un consiglio di investimento: è un esercizio di statistica applicata.

## 🤖 Preparazione al corso AI di EPICODE

Un percorso di 13 moduli, da fare nel tempo libero, per arrivare preparato al corso *Python, AI & Machine Learning* di EPICODE. L'obiettivo che mi sono dato: **non finire i moduli, ma saperli**.

| Parte | Argomenti |
|---|---|
| Basi | [[numpy-array-e-vettorizzazione\|NumPy]], [[pandas-preparare-i-dati\|pandas]], [[statistica-per-il-machine-learning\|statistica per il ML]], [[discesa-del-gradiente\|discesa del gradiente]] |
| Machine learning | [[tipi-di-problemi-e-scikit-learn\|scikit-learn]], [[train-test-e-cross-validation\|validazione]], [[metriche-dei-modelli\|metriche]], [[random-forest-e-gradient-boosting\|alberi e foreste]] |
| Deep learning e testi | [[reti-neurali\|reti neurali]], [[testi-e-embedding\|testi ed embedding]], [[llm-e-prompt\|LLM]] |
| Progetto finale | prevedere il prezzo delle case |
| Extra | [[rag\|RAG]], [[fine-tuning-lora-dpo\|fine-tuning]], [[agenti-ai\|agenti]], [[dal-notebook-al-prodotto\|dal notebook al prodotto]] |

Ogni modulo ha una guida da leggere ed esercizi che scrivo io; le note che ne escono finiscono nella wiki.

## 🧠 Il secondo cervello

Una wiki personale di file Markdown, letta con **Obsidian** e tenuta in ordine con l'aiuto di assistenti AI: io porto il materiale (lezioni, esperimenti, idee) e le note vengono scritte e collegate con l'aiuto dell'AI; poi le rileggo e le correggo. Il grafo mostra come le idee si tengono insieme.

Questo sito è la sua parte pubblica: solo le pagine che scelgo io, con [Quartz](https://quartz.jzhao.xyz).
