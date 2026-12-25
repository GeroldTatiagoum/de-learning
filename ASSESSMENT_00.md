# Assessment 00: Python e SQL

**Regole.** Niente AI né soluzioni cercate online; la documentazione ufficiale è ammessa. P1 e la parte orale vanno fatte senza eseguire codice. Se non sai qualcosa, scrivi "non lo so" e vai avanti: è un'informazione utile, non un errore.

**Preparazione.** Metti `setup_assessment.py` nella radice del repo `de-learning` ed esegui:

```bash
uv run python setup_assessment.py
```

Per l'SQL usa DBeaver (connessione SQLite su `data/assessment.db`) oppure `uv run python -m sqlite3 data/assessment.db`.

---

## Python

### P1. Leggi e prevedi l'output (senza eseguire)

```python
def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags

a = add_tag("raw")
b = add_tag("clean")
print(a, b, a is b)

row = {"id": 1, "meta": {"src": "api"}}
copy = dict(row)
copy["id"] = 2
copy["meta"]["src"] = "csv"
print(row)

nums = (n * n for n in range(4))
print(sum(nums), sum(nums))
```

Scrivi le tre righe stampate e, per ognuna, il perché in una frase.

### P2. Pulizia di un export CSV

Scrivi `clean_orders(path)` che legge `data/orders_export.csv` e restituisce due liste: righe valide e righe scartate **con il motivo dello scarto**. Solo libreria standard.

- Elimina gli spazi superflui; `status` sempre maiuscolo.
- `order_date` arriva come `2026-03-01` o come `01/03/2026` (giorno/mese/anno): convertila in una vera data.
- `amount` arriva in formato italiano (`1.234,50`) se contiene una virgola, altrimenti il punto è il separatore decimale (`99.90`).
- Scarta la riga se manca `order_id` o `customer_id`, se la data non esiste, se l'importo non è un numero o è negativo. Zero è valido.
- **Dopo** gli scarti, se un `order_id` compare più volte tieni solo la riga con `updated_at` più recente. I duplicati superati non sono scarti.

Aggiungi almeno 2 test pytest, sui casi che ritieni più rischiosi.

### P3. File grande

`data/events.jsonl` ha un JSON per riga; alcune righe sono corrotte. Calcola, per ogni paese, numero di `purchase` e incasso totale, più il numero di righe corrotte.

Vincolo: deve funzionare con la stessa memoria anche se il file fosse da 50 GB. Spiega in una frase perché la tua soluzione lo rispetta.

---

## SQL

Gli importi nel database sono interi, in euro.

### S1. Classifica per regione

Per ogni regione, i primi 2 clienti per fatturato (`quantity * unit_price`) sui soli ordini `COMPLETED`. I pari merito vanno inclusi. Colonne: `region, name, revenue, position`.

### S2. Dallo storico allo stato attuale

`customer_changes` registra ogni modifica ai clienti (`I` insert, `U` update, `D` delete). Ricava la situazione attuale: una riga per cliente ancora esistente, con l'ultima versione dei dati. A parità di `changed_at` vince il `change_id` più alto.

### S3. Trova il bug

Un collega ha scritto questo report. I totali non tornano.

```sql
SELECT o.order_id,
       SUM(i.quantity * i.unit_price) AS order_total,
       SUM(p.amount)                  AS paid_total
FROM orders o
JOIN order_items i ON i.order_id = o.order_id
JOIN payments p    ON p.order_id = o.order_id
GROUP BY o.order_id;
```

1. Quali ordini mostrano numeri sbagliati, e perché?
2. Quali ordini mancano dal report, e perché?
3. Riscrivila in modo corretto, con tutti gli ordini (0 se non ci sono pagamenti).

---

## Orale

Massimo 4 frasi ciascuna, con parole tue, come a un colloquio.

- **O1.** Qual è la differenza tra ETL ed ELT, e perché l'ELT si è diffuso con il cloud?
- **O2.** Una pipeline notturna fallisce a metà e viene rilanciata. Che cosa deve garantire perché i dati restino corretti?
- **O3.** Perché non si fanno girare i report analitici direttamente sul database dell'applicazione?

---

## Consegna

Incolla in chat risposte e codice, tutto insieme o una sezione alla volta. Indica anche quanto ti sei sentito sicuro su ogni esercizio, da 1 a 5: confrontare la sicurezza percepita con il risultato aiuta a decidere cosa approfondire.
