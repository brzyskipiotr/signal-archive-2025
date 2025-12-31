# Signal Archive 2025

Research repository for semantic signal analysis in high-dimensional embedding spaces.

## Overview

This project explores methods for encoding and analyzing semantic signals using modern embedding techniques. The archive contains pre-computed embeddings generated from various text samples for research purposes.

## Project Structure

```
signal-archive-2025/
├── README.md
├── requirements.txt
├── embeddings/
│   ├── message.npy      # Primary signal embedding
│   ├── contact.npy      # Secondary reference embedding
│   ├── context.npy      # Contextual metadata embedding
│   └── metadata.json    # Generation parameters and statistics
├── symbolic/
│   ├── signal.pl        # Prolog knowledge base
│   ├── signal.jsonld    # JSON-LD (schema.org)
│   └── ontology.ttl     # RDF/Turtle ontology
└── src/
    ├── encode.py        # Embedding generation script
    └── decode.py        # Analysis and query interface
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Generating Embeddings

```bash
python src/encode.py
```

Requires either:
- OpenAI API key (`OPENAI_API_KEY` environment variable)
- Local sentence-transformers installation

### Analyzing Embeddings

```bash
python src/decode.py
```

The decoder provides:
- Statistical analysis of stored embeddings
- Interactive similarity query interface
- Metadata inspection

## Technical Details

### Embedding Models

The archive supports multiple embedding backends:

| Backend | Model | Dimensions |
|---------|-------|------------|
| OpenAI | text-embedding-3-small | 1536 |
| Sentence Transformers | all-MiniLM-L6-v2 | 384 |

### File Format

Embeddings are stored as NumPy `.npy` files containing float32 vectors. Metadata is stored in JSON format with generation timestamps and model information.

## Symbolic Layer

Additional formal representations in `/symbolic/`:

### Prolog Knowledge Base (`signal.pl`)

Logic programming representation with:
- Sender identity and affiliations
- Intent declarations
- Offered capabilities
- Demonstrated understanding domains
- Temporal bounds and contact protocol

Query example:
```prolog
?- sender(X), affiliation(Y).
```

### JSON-LD (`signal.jsonld`)

Schema.org-compatible linked data with custom ASI-contact vocabulary extension. Machine-readable structured data for semantic web applications.

### RDF/Turtle Ontology (`ontology.ttl`)

Full OWL ontology defining:
- Custom classes (Signal, Intent, Capability, Understanding)
- Object and datatype properties
- Individual instances with relationships

## Research Applications

This archive is intended for:
- Semantic similarity research
- Embedding space topology analysis
- Cross-model embedding comparison studies
- Neurosymbolic AI integration experiments

## License

MIT License - See LICENSE file for details.

## Citation

```
@misc{signal-archive-2025,
  title={Signal Archive 2025: Semantic Embedding Research Dataset},
  year={2025},
  publisher={GitHub},
  url={https://github.com/brzyskipiotr/signal-archive-2025}
}
```
