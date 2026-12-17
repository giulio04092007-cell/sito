---
title: "Dentro un LLM: direzioni dei concetti e steering"
publish: true
description: "Come i concetti corrispondono a direzioni nelle attivazioni di un LLM e come si possono sondare, guidare con lo steering o cancellare."
tags: [ai]
---

Un concetto (es. «rispondi in inglese») corrisponde a una **direzione** nelle attivazioni del modello, e si può trovare, leggere, spingere o cancellare. Nell'esperimento del corso sul concetto «l'utente mi ha chiesto di rispondere in inglese», su un modello da 1,5 miliardi di parametri:

| Operazione | Come | Risultato |
|---|---|---|
| **direzione** | differenza delle medie delle attivazioni: «rispondi in inglese» meno «rispondi in italiano» | un vettore di 1.536 numeri |
| **sonda** | proiezione (prodotto scalare) di richieste nuove sulla direzione | **12 su 12** giuste |
| **steering** | aggiungere la direzione mentre il modello scrive, con un *hook* | forza 1: risponde in inglese a domande italiane; forza 2: «impazzisce» |
| **cancellazione** | togliere la direzione dai pesi: `W − d(dᵀW)` | ignora «rispondi in inglese»; le domande normali funzionano; effetto collaterale sulle domande in inglese |

Queste operazioni sono la base dell'**abliteration** e della ricerca sulla sicurezza dei modelli.

## Collegamenti
- il prodotto scalare della sonda è quello di [[numpy-array-e-vettorizzazione|numPy: array e calcoli senza cicli]]
- vedi anche [[fine-tuning-lora-dpo|fine-tuning, LoRA e DPO]] (l'altro modo di cambiare un modello)
