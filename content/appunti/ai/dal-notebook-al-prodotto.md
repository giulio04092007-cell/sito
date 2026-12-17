---
title: "Dal notebook al prodotto"
publish: true
description: "Gli strumenti essenziali per portare un modello di machine learning fuori dal notebook: ambienti virtuali, Git, SQL, MLflow, FastAPI, test e Docker."
tags: [ai]
---

Portare un modello fuori dal notebook significa trasformarlo in un programma che altri possono usare.

| Pezzo | A cosa serve | La regola da ricordare |
|---|---|---|
| `.venv` | librerie del progetto isolate dal Python globale | non installare librerie pesanti sul Python globale |
| `.env` + `load_dotenv()` | chiavi API fuori dal codice | una chiave API finita in un commit pubblico va considerata rubata |
| Git + `.gitignore` | cronologia; esclude `.venv/`, `.env`, `*.db`, modelli pesanti | |
| SQL | `SELECT`, `WHERE`, `GROUP BY`, `JOIN` | segnaposto `?`, mai testo attaccato: altrimenti **SQL injection** |
| MLflow | registra ogni prova con parametri e metriche | la preparazione dei dati va **dentro** la pipeline salvata |
| `joblib` | salva il modello | si riapre solo con la stessa versione di scikit-learn: versioni fissate |
| FastAPI + Pydantic | il modello via HTTP, dati validati (errore 422), documentazione su `/docs` | |
| `pytest` | test di **buon senso** sul modello: valori ragionevoli, rifiuto di dati assurdi | |
| Gradio + Hugging Face Spaces | una demo web gratis | |
| Docker | tutto impacchettato, gira identico ovunque | `.dockerignore` esclude `.env`; l'ordine dei passi conta |

Quando si pubblica un progetto su GitHub servono un README, un file `requirements.txt` e risultati onesti, senza mai caricare dati personali né chiavi.

## Collegamenti
- MCP e strumenti: [[agenti-ai|agenti AI]]
