# DATA ENGINEERING LEARNING TRACKER

**Ultimo aggiornamento:** 2026-12-25
**Punto di ripresa:** Modulo 1, argomento 1.1 (esercizi E1.1.1–E1.1.3), poi Assessment 00
**Prossimo obiettivo:** creare il repo `de-learning`, consegnare l'Assessment 00 e calibrare i Moduli 1 e 2

## Legenda

**Stati:** NOT STARTED · IN PROGRESS · PRACTICE (teoria fatta, esercizi aperti) · COMPLETED

**COMPLETED richiede tutto questo:** teoria compresa, esercizi fondamentali fatti, spiegazione senza appunti, verifica superata, caso d'uso reale riconosciuto.

**Priorità:** ESSENTIAL (senza, il colloquio non si supera) · IMPORTANT (fa la differenza) · OPTIONAL (solo se un'offerta concreta lo chiede)

---

## 1. Stato dei moduli

| # | Modulo | Priorità | Stato |
|---|---|---|---|
| 0 | Assessment iniziale | ESSENTIAL | IN PROGRESS |
| 1 | Python per il Data Engineering | ESSENTIAL | IN PROGRESS |
| 2 | SQL analitico | ESSENTIAL | NOT STARTED |
| 3 | Fondamenti di Data Engineering + Progetto 1 | ESSENTIAL | NOT STARTED |
| 4 | Data Warehousing e Data Modeling | ESSENTIAL | NOT STARTED |
| 5 | Apache Spark e PySpark | ESSENTIAL | NOT STARTED |
| 6 | Databricks e Delta Lake + Progetto 2 | ESSENTIAL | NOT STARTED |
| 7 | Azure: ADLS Gen2, Data Factory, Fabric | ESSENTIAL | NOT STARTED |
| 8 | Orchestrazione e Airflow | IMPORTANT | NOT STARTED |
| 9 | Data Quality, monitoring, performance | IMPORTANT | NOT STARTED |
| 10 | Docker e CI/CD per pipeline dati | IMPORTANT | NOT STARTED |
| 11 | Progetto 3: piattaforma Azure end-to-end | ESSENTIAL | NOT STARTED |
| 12 | Preparazione finale ai colloqui | ESSENTIAL | NOT STARTED |

**Soglia per iniziare a candidarsi:** Moduli 1–6 COMPLETED e Progetti 1 e 2 su GitHub. I Moduli 7–11 proseguono mentre fai i colloqui.

### Modifiche rispetto all'ordine iniziale

- **Data Modeling prima di Spark.** Sfrutta l'SQL che già usi e serve per progettare il layer Gold.
- **Git e pytest dal Modulo 1**, non alla fine. Il Modulo 10 copre solo Docker e CI/CD.
- **Microsoft Fabric aggiunto** al Modulo 7: compare accanto a Databricks in diverse offerte italiane.

---

## 2. Programma dettagliato

### Modulo 0 – Assessment iniziale

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 0.1 | Python: semantica, pulizia dati, streaming di file | ESSENTIAL | IN PROGRESS |
| 0.2 | SQL: ranking, stato attuale da storico, fan-out | ESSENTIAL | IN PROGRESS |
| 0.3 | Orale: ETL/ELT, idempotenza, OLTP/OLAP | ESSENTIAL | IN PROGRESS |

### Modulo 1 – Python per il Data Engineering

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 1.1 | Ambiente e struttura del progetto (uv, pyproject, src layout, ruff) | ESSENTIAL | IN PROGRESS |
| 1.2 | Python per chi viene da Java: mutabilità, comprehension, generatori, context manager | ESSENTIAL | NOT STARTED |
| 1.3 | Type hints e dataclass | IMPORTANT | NOT STARTED |
| 1.4 | File: CSV, JSON, JSONL, Parquet | ESSENTIAL | NOT STARTED |
| 1.5 | Errori, logging, configurazione e segreti | ESSENTIAL | NOT STARTED |
| 1.6 | Ingestion da API REST: paginazione, retry, rate limit | ESSENTIAL | NOT STARTED |
| 1.7 | Pandas: trasformazioni, join, groupby, tipi, memoria | ESSENTIAL | NOT STARTED |
| 1.8 | Python e database: caricamento bulk, upsert, transazioni | ESSENTIAL | NOT STARTED |
| 1.9 | Test con pytest: fixture, parametrizzazione, mock | IMPORTANT | NOT STARTED |
| 1.10 | asyncio e multiprocessing | OPTIONAL | NOT STARTED |

### Modulo 2 – SQL analitico

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 2.1 | Grana, fan-out e duplicati nelle join | ESSENTIAL | NOT STARTED |
| 2.2 | CTE e query leggibili | ESSENTIAL | NOT STARTED |
| 2.3 | Window function: ranking, LAG/LEAD, totali cumulati, frame | ESSENTIAL | NOT STARTED |
| 2.4 | Deduplica, MERGE e upsert | ESSENTIAL | NOT STARTED |
| 2.5 | Gaps and islands, sessionizzazione | IMPORTANT | NOT STARTED |
| 2.6 | Piani di esecuzione, indici, partizioni, storage a colonne | IMPORTANT | NOT STARTED |

### Modulo 3 – Fondamenti di Data Engineering + Progetto 1

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 3.1 | ETL ed ELT, OLTP e OLAP | ESSENTIAL | NOT STARTED |
| 3.2 | Data Lake, Data Warehouse, Lakehouse | ESSENTIAL | NOT STARTED |
| 3.3 | Full load, incrementale, watermark, CDC | ESSENTIAL | NOT STARTED |
| 3.4 | Idempotenza, backfill, late data | ESSENTIAL | NOT STARTED |
| 3.5 | Formati: CSV, JSON, Avro, Parquet | ESSENTIAL | NOT STARTED |
| 3.6 | Batch e streaming: quando serve cosa | IMPORTANT | NOT STARTED |

### Modulo 4 – Data Warehousing e Data Modeling

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 4.1 | Dal 3NF al modello dimensionale: fatti, dimensioni, grana | ESSENTIAL | NOT STARTED |
| 4.2 | Star schema e snowflake | ESSENTIAL | NOT STARTED |
| 4.3 | Slowly Changing Dimensions (tipi 1 e 2) | ESSENTIAL | NOT STARTED |
| 4.4 | Surrogate key, dimensioni conformi, tipi di fact table | IMPORTANT | NOT STARTED |
| 4.5 | dbt | OPTIONAL | NOT STARTED |
| 4.6 | Data Vault | OPTIONAL | NOT STARTED |

### Modulo 5 – Apache Spark e PySpark

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 5.1 | Architettura: driver, executor, job, stage, task | ESSENTIAL | NOT STARTED |
| 5.2 | Lazy evaluation, trasformazioni narrow e wide, shuffle | ESSENTIAL | NOT STARTED |
| 5.3 | DataFrame API e Spark SQL | ESSENTIAL | NOT STARTED |
| 5.4 | Join: broadcast e sort-merge | ESSENTIAL | NOT STARTED |
| 5.5 | Partizionamento, skew, small files, AQE | ESSENTIAL | NOT STARTED |
| 5.6 | Spark UI e lettura dei piani | IMPORTANT | NOT STARTED |
| 5.7 | UDF, cache e loro costo | IMPORTANT | NOT STARTED |
| 5.8 | Pandas o PySpark: criteri di scelta | ESSENTIAL | NOT STARTED |
| 5.9 | Structured Streaming, basi | IMPORTANT | NOT STARTED |
| 5.10 | Scala | OPTIONAL | NOT STARTED |

### Modulo 6 – Databricks e Delta Lake + Progetto 2

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 6.1 | Workspace, compute, notebook, integrazione Git | ESSENTIAL | NOT STARTED |
| 6.2 | Delta Lake: transaction log, ACID, time travel | ESSENTIAL | NOT STARTED |
| 6.3 | MERGE, schema enforcement ed evolution | ESSENTIAL | NOT STARTED |
| 6.4 | Medallion Architecture | ESSENTIAL | NOT STARTED |
| 6.5 | Ingestion incrementale con Auto Loader | IMPORTANT | NOT STARTED |
| 6.6 | Job e pipeline dichiarative | IMPORTANT | NOT STARTED |
| 6.7 | Unity Catalog | IMPORTANT | NOT STARTED |
| 6.8 | OPTIMIZE, clustering, VACUUM | IMPORTANT | NOT STARTED |

### Modulo 7 – Azure

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 7.1 | Resource group, identità, RBAC, Key Vault, costi | ESSENTIAL | NOT STARTED |
| 7.2 | ADLS Gen2: struttura, permessi, organizzazione dei layer | ESSENTIAL | NOT STARTED |
| 7.3 | Data Factory: pipeline, dataset, linked service, trigger | ESSENTIAL | NOT STARTED |
| 7.4 | Data Factory: parametri, caricamenti incrementali, gestione errori | ESSENTIAL | NOT STARTED |
| 7.5 | Azure Databricks integrato con ADLS e ADF | ESSENTIAL | NOT STARTED |
| 7.6 | Microsoft Fabric: concetti e confronto con Databricks | IMPORTANT | NOT STARTED |
| 7.7 | Azure Synapse: riconoscerlo nei progetti esistenti | OPTIONAL | NOT STARTED |

### Modulo 8 – Orchestrazione e Airflow

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 8.1 | Che cosa fa un orchestratore; Airflow, ADF e Databricks Jobs a confronto | ESSENTIAL | NOT STARTED |
| 8.2 | DAG, task, operator, sensor, XCom | IMPORTANT | NOT STARTED |
| 8.3 | Scheduling, retry, backfill, idempotenza | IMPORTANT | NOT STARTED |

### Modulo 9 – Data Quality, monitoring, performance

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 9.1 | Dimensioni della qualità, controlli, quarantena | ESSENTIAL | NOT STARTED |
| 9.2 | Test di trasformazioni PySpark | IMPORTANT | NOT STARTED |
| 9.3 | Monitoring, alerting, SLA, lineage | IMPORTANT | NOT STARTED |
| 9.4 | Tuning di un job end-to-end | IMPORTANT | NOT STARTED |

### Modulo 10 – Docker e CI/CD

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 10.1 | Docker e Compose per pipeline Python | IMPORTANT | NOT STARTED |
| 10.2 | GitHub Actions: lint, test, build | IMPORTANT | NOT STARTED |
| 10.3 | Deploy tra ambienti (Databricks e ADF) | IMPORTANT | NOT STARTED |
| 10.4 | Terraform | OPTIONAL | NOT STARTED |
| 10.5 | Kubernetes | OPTIONAL | NOT STARTED |

### Modulo 11 – Progetto 3

Requisiti nella sezione 4. Stato: NOT STARTED.

### Modulo 12 – Preparazione finale ai colloqui

| # | Argomento | Priorità | Stato |
|---|---|---|---|
| 12.1 | Raccontare i tre progetti e le scelte fatte | ESSENTIAL | NOT STARTED |
| 12.2 | Live coding SQL e Python | ESSENTIAL | NOT STARTED |
| 12.3 | System design di una pipeline | ESSENTIAL | NOT STARTED |
| 12.4 | Simulazioni complete, in italiano e in inglese | ESSENTIAL | NOT STARTED |
| 12.5 | CV e profilo: valorizzare il backend Java | ESSENTIAL | NOT STARTED |

---

## 3. Esercizi

| ID | Esercizio | Stato | Esito |
|---|---|---|---|
| E1.1.1 | Creare e pubblicare il repo `de-learning` | Assegnato | – |
| E1.1.2 | `parse_amount` con test | Assegnato | – |
| E1.1.3 | Ricostruire l'ambiente da zero e spiegarlo | Assegnato | – |
| A00-P1 | Prevedere l'output | Assegnato | – |
| A00-P2 | Pulizia export CSV | Assegnato | – |
| A00-P3 | Aggregare un file grande | Assegnato | – |
| A00-S1 | Classifica per regione | Assegnato | – |
| A00-S2 | Stato attuale da storico | Assegnato | – |
| A00-S3 | Trovare il bug nel report | Assegnato | – |
| A00-O1–O3 | Domande orali | Assegnato | – |

---

## 4. Progetti

| # | Progetto | Dopo i moduli | Stato |
|---|---|---|---|
| 1 | **Python Data Processing:** API REST, CSV e JSON, pulizia, duplicati ed errori, database. Python, Pandas, SQL | 1–3 | NOT STARTED |
| 2 | **Databricks Lakehouse:** Bronze, Silver, Gold con PySpark e Delta Lake, data quality | 4–6 | NOT STARTED |
| 3 | **Azure End-to-End:** ADF, ADLS Gen2, Azure Databricks, PySpark, Delta, SQL, automazione, monitoring, data quality | 7–10 | NOT STARTED |

I progetti usano lo stesso dominio (ordini, clienti, pagamenti), così ognuno riusa dati e codice del precedente.

---

## 5. Competenze

### Dichiarate, usate come base e non da ristudiare

| Competenza | A cosa serve qui |
|---|---|
| Java avanzato | JVM, memoria e concorrenza: utile per capire gli executor di Spark |
| Spring Boot, microservizi | Struttura del codice, configurazione, retry, logging |
| API REST | Ingestion dal lato client (1.6) |
| Hibernate/JPA | Transazioni; la modellazione analitica segue invece logiche diverse |

### Da verificare

| Competenza | Dove si verifica | Esito |
|---|---|---|
| Python, dopo tre anni di pausa | A00 P1–P3 | – |
| SQL: join, aggregazioni, window function | A00 S1–S3 | – |
| Pandas | 1.7 | – |
| Git: branch, pull request, conflitti | E1.1.1 e revisioni successive | – |
| Docker | 10.1 | – |

### Acquisite e verificate

Nessuna finora.

### Lacune individuate

Nessuna finora: si compila dopo l'Assessment 00.

### Da ripassare prima dei colloqui

Nessuna finora.

---

## 6. Domande di colloquio

| Domanda | Modulo | Voto migliore |
|---|---|---|
| What is the difference between ETL and ELT? | 3 | – |
| What is a Data Lake? | 3 | – |
| What is a Data Warehouse? | 3 | – |
| What is a Lakehouse? | 3 | – |
| What is the difference between batch and streaming processing? | 3 | – |
| What is Apache Spark? | 5 | – |
| How does distributed processing work? | 5 | – |
| What is data partitioning? | 5 | – |
| How do you optimize a Spark job? | 5 | – |
| What is the difference between Pandas and PySpark? | 5 | – |
| What is Delta Lake? | 6 | – |
| What is the Medallion Architecture? | 6 | – |
| How do you manage data quality? | 9 | – |
| How do you design a scalable data pipeline? | 12 | – |

---

## 7. Note su strumenti e certificazioni

- **Databricks Free Edition:** gratuita, solo serverless, senza Scala e senza compute configurabile. Per studiare executor, partizioni e Spark UI useremo quindi anche Spark in locale.
- **Certificazioni:** DP-203 è ritirata dal 31 marzo 2025, ignora i corsi che la preparano. Da valutare dopo il Progetto 2: Databricks Data Engineer Associate oppure Microsoft DP-750 (Azure Databricks). DP-700 riguarda Fabric.

---

## 8. Registro sessioni

| Data | Attività | Prossimo passo |
|---|---|---|
| 2026-12-25 | Roadmap, tracker, Assessment 00 assegnato, spiegazione 1.1 | Esercizi E1.1.1–E1.1.3, poi Assessment 00 |
