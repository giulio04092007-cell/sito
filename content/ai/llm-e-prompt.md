---
title: "LLM: come funzionano e come usarli da Python"
publish: true
description: "Come funziona un LLM sotto il cofano e le tecniche principali per usarlo da Python: prompt, output strutturato con Pydantic e gestione delle chiavi API."
tags: [ai]
---

Un LLM usato dentro un programma, non in chat.

## Come funziona
- Prevede il **token** (pezzo di parola) successivo dato un testo, grazie a una rete chiamata **Transformer**.
- Con l'**attention**, per ogni parola la rete guarda tutte le parole **precedenti** (non quelle che devono ancora arrivare) e decide a quali fare attenzione.

## Come si usa bene
- **Zero-shot**: si chiede il compito senza esempi. **Few-shot**: si mettono nel prompt 2-5 esempi già risolti, utile per compiti particolari o formati precisi.
- **Output strutturato** con Pydantic: una classe `BaseModel` obbliga la risposta ad avere la forma JSON giusta.
  ⚠️ Lo schema vincola la **forma**, non la **verità**: l'LLM può comunque sbagliare giudizio o troncare la risposta, quindi serve `try/except ValidationError`.
- Leggere testo libero con `.strip().lower()` è fragile: basta un «Certo! Ecco: positiva.» per rompere il codice.
- Un LLM può anche **etichettare i dati** per allenare poi un modello più piccolo e veloce.

## Le chiavi API
La chiave API è come una password: non va mai messa dentro un file di codice né caricata su GitHub, ma letta dalle variabili d'ambiente con `os.environ`.

## Collegamenti
- per farlo rispondere sui propri documenti: [[rag|RAG: un LLM che risponde sui propri documenti]]
- per fargli usare strumenti: [[agenti-ai|agenti AI]]
- per cambiarlo davvero: [[fine-tuning-lora-dpo|fine-tuning, LoRA e DPO]]; per guardarci dentro: [[dentro-un-llm|dentro un LLM: direzioni dei concetti e steering]]
- si basa su [[testi-e-embedding|testi in numeri: TF-IDF ed embedding]]
