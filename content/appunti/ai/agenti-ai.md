---
title: "Agenti AI"
publish: true
description: "Come funziona un agente AI: il ciclo tra LLM e strumenti, le regole di sicurezza e il protocollo MCP per esporre funzioni agli assistenti."
tags: [ai]
---

Un LLM dotato di **strumenti**, che lavora in un ciclo finché non ha la risposta.

## Il ciclo
richiesta → l'LLM sceglie uno strumento → **il codice** lo esegue → l'LLM legge il risultato → … → risposta.
Servono gestione degli errori e un **limite ai passi**.

## Le regole chiave
- Uno strumento è una funzione con una buona **docstring**: è l'unica cosa che l'LLM legge.
- L'LLM non esegue niente: scrive una richiesta di chiamata in JSON, ed è il codice a eseguirla.
- **Sicurezza**: lo strumento controlla sempre quello che riceve, niente `eval`, e serve una **conferma umana** per le azioni irreversibili.

## MCP
Un server MCP (*Model Context Protocol*) espone strumenti (nome, descrizione, parametri) a qualunque assistente compatibile; anche lì gli input ricevuti vanno sempre controllati.

## Collegamenti
- come si misura se un agente sceglie bene: [[valutare-app-con-llm|valutare un'app con LLM]]
- si basa su [[llm-e-prompt|LLM: come funzionano e come usarli da Python]] (output strutturato in JSON)
