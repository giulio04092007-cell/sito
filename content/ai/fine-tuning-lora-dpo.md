---
title: "Fine-tuning, LoRA e DPO"
publish: true
description: "Come adattare un modello già allenato a un compito specifico con fine-tuning completo, LoRA e DPO, più i cinque passi del ciclo di addestramento in PyTorch."
tags: [ai]
---

Riaddestrare un modello già allenato per adattarlo a un compito preciso.


I risultati qui sotto sono quelli degli esperimenti della guida del corso (moduli facoltativi), non prove fatte da me.

| Tecnica | Cosa fa | Risultato |
|---|---|---|
| **Fine-tuning di BERT** | riaddestra BERT italiano (110 milioni di parametri) su 225 recensioni | test **100%**, frasi difficili circa **80%**; TF-IDF sulle 16 frasi difficili **50%** |
| **LoRA** | allena solo lo **0,1%** dei parametri con due piccole matrici A e B (il «rango» ne decide la grandezza) e salva un adattatore di pochi MB | trasformare frasi in JSON: prima **0 su 20**, dopo circa **100%** JSON validi e circa **85%** giusti |
| **DPO** | quando non esiste **la** risposta giusta ma risposte migliori e peggiori: allena su coppie preferita/scartata guardando il **margine rispetto al modello di riferimento** (quello di partenza); β fa da guinzaglio per non allontanarsene troppo | risposte brevi: da circa **71** a circa **16** parole in media |

## I cinque passi di PyTorch
`out = modello(x)` → `loss = criterio(out, y)` → `loss.backward()` → `optimizer.step()` → `optimizer.zero_grad()`:
sono gli stessi quattro passi delle [[reti-neurali|reti neurali]], più l'azzeramento dei **gradienti** prima del giro successivo.

Per allenare un LLM, le etichette del **prompt** valgono `-100`: in questo modo il modello impara solo dalla risposta e non a ripetere la domanda.

## Trappole
- Con un guinzaglio β troppo debole il modello si allontana troppo da quello di partenza e «bara» con risposte vuote come «Certo, ora.».
- Con i modelli grandi i risultati cambiano un po' da un computer all'altro.

## Collegamenti
- si basa su [[reti-neurali|reti neurali]] e [[llm-e-prompt|LLM: come funzionano e come usarli da Python]]
- vedi anche [[dentro-un-llm|dentro un LLM: direzioni dei concetti e steering]]
