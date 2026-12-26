# Validation record

Baseline: 26 December 2026. Evidence is summarized from observed setup logs and interactive tests on the personal research lab. This is not an independently certified test report.

| Component | Observed result | Scope |
|---|---|---|
| HTML, PDF and OCR extraction | Passed | Authenticated HTTP test inputs |
| Public browser extraction | Passed | Playwright integration; representative public webpage |
| Private URL rejection | Passed | Representative rejection test, not an exhaustive security assessment |
| BGE-M3 embeddings | Passed | Local embedding test |
| Qdrant storage and retrieval | Passed | Known document indexed and semantically retrieved |
| n8n research memory | Passed | Interactive search, including a known economics study note and a no-match query |
| n8n public webpage tool | Passed | Public reserved-domain documentation summarized with a source URL |
| Document rendering | Passed | Word and Excel content checked; PDF verified |
| Report generation and retrieval | Passed | User confirmed Word, PDF, Excel and Markdown downloads after correcting download navigation |
| Research database | Passed | Python/R database connections and sample spatial query in the complementary analytical environment |
| Recovery capture | Passed within scope | SQLite backups checked; PostgreSQL logical dump and Qdrant snapshot captured; encrypted archive decrypted/listed and checksum verified on server |
| Separate computer copy | Transferred | Client-side checksum comparison not recorded |
| Complete new-host recovery | Not tested | Exact recovery is not yet independently demonstrated |

## Interactive examples

- A query about opportunity cost returned a practical agricultural example after the research memory tool reported no relevant documents.
- A query on inflation and purchasing power retrieved an indexed personal economics note and identified its source.
- The public webpage tool summarized the IANA reserved-domains page and returned the source URL.
- A report-enabled agent generated downloadable research documents in four formats.

The examples show tool operation and retrieval behavior, not the accuracy of every claim made by a language model.

## Limitations

The initial recovery capture does not include the separate inference computer's Ollama models/configuration or exact Docker image binaries. Build inputs, reverse proxy/DNS dependencies and a clean-host restoration require further verification. Local inference performance depends on the available hardware. Public reports must be checked against original sources, and empirical claims must be validated separately.
