# Local AI Research Lab

**A self-hosted research and analytics platform for economics, public policy and computational social science.**

Isaac Opoku · Independent technical project · December 2026

## Overview

I deployed and integrated a local AI research environment to connect natural-language questions with public web research, document processing, semantic retrieval and downloadable reports. The project brings together research methods and practical data infrastructure, using AI-assisted development and hands-on deployment and verification.

The tested local inference workflow uses Ollama rather than a paid hosted language-model API. Public web research requires internet access, and AI-generated findings require independent source verification.

## Architecture

```mermaid
flowchart TD
    U[Researcher] --> N[n8n research agent]
    U --> UI[Open WebUI]
    UI --> L[Ollama local inference]
    N --> L
    N --> S[SearXNG web search]
    N --> A[Restricted proxy and authenticated API]
    A --> D[Document extraction]
    A --> B[Playwright browser worker]
    A --> M[Semantic retrieval]
    M --> E[BGE-M3 embeddings]
    E --> Q[(Qdrant vector database)]
    A --> R[Report generation]
    R --> F[Research output archive]
    F -. Independent analysis .-> J[JupyterLab and RStudio]
    J --> P[(PostgreSQL / PostGIS)]
```

The analytical workspaces complement the research agent; the diagram does not imply automatic R or Python execution by the agent.

## Capabilities

| Capability | Implementation |
|---|---|
| Local AI inference | Ollama, Open WebUI |
| Research orchestration | n8n, Python/FastAPI, internal REST tools |
| Public web research | SearXNG, Playwright, Trafilatura |
| Document processing | PyMuPDF, Tesseract OCR, Apache Tika, Docling |
| Semantic document retrieval | BGE-M3 embeddings and Qdrant |
| Downloadable reports | Word, PDF, Excel and Markdown |
| Quantitative and spatial analysis | Python, R, JupyterLab, RStudio, PostgreSQL/PostGIS |
| Deployment and maintenance | Ubuntu, Docker, systemd, restricted service accounts and network controls |

## Validation

The deployed baseline was checked using extraction tests, semantic storage and retrieval tests, authenticated tool requests, n8n chat tests, and actual report downloads. Database backups were captured, an encrypted archive was decrypted and listed successfully, and a copy was transferred to a separate computer.

See the [validation record](docs/VALIDATION.md) for the scope and limitations of those checks.

## Research demonstration

[Digital inequality and socioeconomic outcomes](examples/README.md) contains a small, fully reproducible Python analysis using explicitly fictional Ghana-inspired district data. It demonstrates a research question, data validation, descriptive statistics, a simple linear regression and a written interpretation. It is an independent portfolio example, not a real empirical study or output captured from the deployed agent.

Run it without installing third-party packages:

```sh
python examples/analyze.py
python -m unittest discover -s examples -p "test_*.py"
```

Read the [generated example report](examples/RESULTS.md).

## Project lessons

- Separate document retrieval from model-generated interpretation.
- Keep source attribution and analytical limitations visible.
- Validate individual tools as well as the complete reporting workflow.
- Use restricted service identities and avoid exposing internal tools unnecessarily.
- Preserve encrypted recovery material separately from version-controlled documentation.

## Portfolio scope

This public repository is a case study, not a distribution of the private deployment. Live configuration, credentials, private documents, raw workflows and recovery archives are deliberately excluded. The observed tests do not constitute a security audit, a full disaster-recovery drill or proof of research accuracy.

[Project notes and professional relevance](docs/PROJECT-NOTES.md)
