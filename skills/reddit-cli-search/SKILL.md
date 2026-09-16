---
name: reddit-cli-search
description: ""
allowed-tools: Bash
---

# Reddit Research — Skill

## Die Pipe

```bash
reddit-cli search_subreddits "topic"                    # 1. Communities entdecken
reddit-cli index_subreddits "query" sub1 sub2 sub3      # 2. Top-Posts und Kommentare indexieren
rag-cli search "query" reddit-cli-posts              # 3. Abrufen
```

Die Schritte 1, 2 und 3 laufen in dieser Reihenfolge. **Schritt 1 mit `search_subreddits` ist zwingend, du überspringst ihn nie, auch dann nicht wenn du die Subreddits zu kennen glaubst.** Entdecke immer zuerst live und wähle dann 3 bis 5 aus den tatsächlich zurückgegebenen Ergebnissen.

## search_subreddits — Communities entdecken

```bash
reddit-cli search_subreddits "machine learning"
reddit-cli search_subreddits "rust programming" --sort-by activity
```

Das Command liefert Subreddit-Namen, Abonnentenzahlen und Beschreibungen. Wähle die 3 bis 5 Communities aus, die für deine Forschungsfrage am relevantesten sind, und übergib sie an `index_subreddits`.

**Sind die Treffer verrauscht oder unpassend, formulierst du die Query neu.** Wiederhole das, bis du relevante Communities hast, und gehe erst danach weiter.

| Argument | Typ | Standard | Beschreibung |
|---|---|---|---|
| query | str | erforderlich | Ein oder mehrere Themen-Keywords |
| --sort-by | relevance/activity | relevance | Sortierreihenfolge |

## index_subreddits — Posts und Kommentare indexieren

```bash
reddit-cli index_subreddits "claude code workflow" ClaudeAI ClaudeCode python
reddit-cli index_subreddits "claude api pricing" ClaudeAI --sort-by hot
```

Das Command holt Posts aus jedem Subreddit samt ihrer Top-Kommentare und schreibt sie in die Collection `reddit-cli-posts`.

| Argument | Typ | Erforderlich | Beschreibung |
|---|---|---|---|
| query | str | ja | Suchbegriffe, das wichtigste Keyword zuerst |
| subreddits | list | ja | Ein oder mehrere Subreddit-Namen ohne das Präfix r/ |
| --sort-by | relevance/hot | nein, Standard ist relevance | Sortiermodus der Suche, siehe unten |

## deep — Deep-Dive in ein einzelnes Subreddit

```bash
reddit-cli deep "rate limiting strategies" learnpython
```

Das Command holt die 50 relevantesten beziehungsweise heißesten Posts zur Query innerhalb eines Subreddits und indexiert sie nach `reddit-cli-posts`. Es nutzt dieselbe Pipeline wie `index_subreddits`, also Deduplizierung, Kommentare, RAG-Index und `--sort-by`.

| Argument | Typ | Erforderlich | Beschreibung |
|---|---|---|---|
| query | str | ja | Suchbegriffe, das wichtigste Keyword zuerst |
| subreddit | str | ja | Ein Subreddit-Name ohne das Präfix r/ |
| --sort-by | relevance/hot | nein, Standard ist relevance | Sortiermodus der Suche, siehe unten |

### Die Wahl von `--sort-by`

- **`relevance`, der Standard** passt zu Themen mit stabiler Faktenlage, bei denen eine drei Jahre alte Antwort immer noch korrekt ist. Das sind Sprach- und Bibliothekssemantik, konzeptionelle How-tos und etablierte Praktiken. Die thematische Präzision ist hier am höchsten, weil `relevance` die engsten Keyword-Treffer findet, unabhängig vom Alter.
- **`hot`** passt zu schnelllebigen Themen, bei denen Aktualität selbst das Qualitätskriterium ist. Das sind Consumer-Elektronik, Modellversionen, Preise und Tooling. `relevance` stellt einen perfekten Themen-Treffer von vor Jahren über einen Bericht von vor Wochen, `hot` gewichtet Aktualität plus Engagement von Haus aus und zeigt stattdessen den heutigen Stand. Die beiden Modi liefern weitgehend verschiedene Posts und nicht dieselbe Menge in neuer Reihenfolge.
- **Vorsicht bei Subreddits mit wenig Traffic.** Wo zu wenig Engagement zum Gewichten da ist, verkommt `hot` zu reiner Chronologie, und thematisch unverwandte neue Posts steigen neben den passenden nach oben. Das kostet Präzision. In Subreddits mit viel Traffic ist der Effekt stark und sauber, ohne dieses Rauschen. Bevorzuge `relevance` in einem Subreddit mit wenig Traffic, es sei denn Aktualität zählt für diese Query eindeutig mehr als Präzision.

## Abrufen mit rag-cli search

Sobald das Indexieren fertig ist:

```bash
rag-cli search "claude code workflow tips" reddit-cli-posts
```

Das Command führt eine dichte Vektorsuche mit Cross-Encoder-Reranking über alle indexierten Posts und Kommentare aus. Nutze dieselben oder eng verwandte Begriffe wie bei der Indexierungs-Query.

## Queries formulieren

- **Halte Queries kurz, mit 1 bis 3 Keywords**, und stelle das wichtigste Keyword nach vorne.
- **Stapele nicht 4 oder mehr Keywords**, sondern wähle die 2 bis 3 markantesten Begriffe.
- **Probiere Synonyme als getrennte Queries**, also erst `"rate limiting"` und dann `"API throttling"`, niemals beides zusammen.
- **Bleiben die Ergebnisse leer**, wechsele die Abstraktionsebene oder nimm einen breiteren Begriff. Nach 2 bis 3 Umformulierungen mit unterschiedlichen Begriffen meldest du NOT FOUND zusammen mit den versuchten Queries.
