#!/usr/bin/env python3
"""
Signal Embedding Decoder
========================
Research tool for analyzing and decoding semantic signals from embedding space.
Part of the Signal Archive 2025 research project.

This script provides utilities for:
- Loading and inspecting stored embeddings
- Semantic similarity search against stored signals
- Statistical analysis of embedding properties
"""

import numpy as np
import json
import os
from pathlib import Path
from typing import Optional, Dict, List, Tuple

# Try OpenAI first, fall back to sentence-transformers
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

try:
    from sentence_transformers import SentenceTransformer
    ST_AVAILABLE = True
except ImportError:
    ST_AVAILABLE = False


class SignalDecoder:
    """Decoder and analyzer for semantic signal embeddings."""

    def __init__(self, embeddings_dir: Optional[Path] = None):
        self.embeddings_dir = embeddings_dir or Path(__file__).parent.parent / "embeddings"
        self.embeddings: Dict[str, np.ndarray] = {}
        self.metadata: Dict = {}
        self.encoder = None
        self.method = None

        self._load_embeddings()
        self._init_encoder()

    def _load_embeddings(self):
        """Load all embeddings from the archive."""
        # Load metadata
        metadata_path = self.embeddings_dir / "metadata.json"
        if metadata_path.exists():
            with open(metadata_path, "r", encoding="utf-8") as f:
                self.metadata = json.load(f)

        # Load numpy files
        for npy_file in self.embeddings_dir.glob("*.npy"):
            name = npy_file.stem
            self.embeddings[name] = np.load(npy_file)

    def _init_encoder(self):
        """Initialize encoder matching the archive's method if possible."""
        target_method = self.metadata.get("encoder", {}).get("method", "sentence-transformers")

        if target_method == "openai" and OPENAI_AVAILABLE and os.getenv("OPENAI_API_KEY"):
            self.client = OpenAI()
            self.method = "openai"
            self.model_name = self.metadata.get("encoder", {}).get("model", "text-embedding-3-small")
        elif ST_AVAILABLE:
            model = self.metadata.get("encoder", {}).get("model", "all-MiniLM-L6-v2")
            if target_method != "openai":
                self.encoder = SentenceTransformer(model)
            else:
                self.encoder = SentenceTransformer("all-MiniLM-L6-v2")
            self.method = "sentence-transformers"
        else:
            self.method = None
            print("Warning: No encoder available. Query functions disabled.")

    def encode_query(self, text: str) -> Optional[np.ndarray]:
        """Encode a query text for similarity comparison."""
        if self.method == "openai":
            response = self.client.embeddings.create(
                input=text,
                model=self.model_name
            )
            return np.array(response.data[0].embedding, dtype=np.float32)
        elif self.method == "sentence-transformers":
            return self.encoder.encode(text, convert_to_numpy=True).astype(np.float32)
        return None

    def cosine_similarity(self, a: np.ndarray, b: np.ndarray) -> float:
        """Compute cosine similarity between two vectors."""
        return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

    def query(self, text: str) -> List[Tuple[str, float]]:
        """
        Query the archive with text, returning similarity scores.

        Returns list of (signal_name, similarity) sorted by similarity.
        """
        query_vec = self.encode_query(text)
        if query_vec is None:
            return []

        results = []
        for name, embedding in self.embeddings.items():
            # Handle dimension mismatch gracefully
            if query_vec.shape != embedding.shape:
                continue
            sim = self.cosine_similarity(query_vec, embedding)
            results.append((name, sim))

        return sorted(results, key=lambda x: -x[1])

    def analyze(self, name: str) -> Dict:
        """Analyze properties of a stored embedding."""
        if name not in self.embeddings:
            return {"error": f"Embedding '{name}' not found"}

        emb = self.embeddings[name]
        return {
            "name": name,
            "dimensions": emb.shape[0],
            "dtype": str(emb.dtype),
            "norm": float(np.linalg.norm(emb)),
            "mean": float(np.mean(emb)),
            "std": float(np.std(emb)),
            "min": float(np.min(emb)),
            "max": float(np.max(emb)),
            "nonzero": int(np.count_nonzero(emb)),
            "sparsity": float(1 - np.count_nonzero(emb) / emb.shape[0])
        }

    def list_signals(self) -> List[str]:
        """List all available signal names."""
        return list(self.embeddings.keys())

    def get_metadata(self) -> Dict:
        """Get archive metadata."""
        return self.metadata


def main():
    """Interactive signal decoder interface."""
    decoder = SignalDecoder()

    print("=" * 60)
    print("Signal Archive 2025 - Decoder Interface")
    print("=" * 60)

    # Display metadata
    meta = decoder.get_metadata()
    print(f"\nProject: {meta.get('project', 'unknown')}")
    print(f"Created: {meta.get('created', 'unknown')}")
    print(f"Encoder: {meta.get('encoder', {}).get('method', 'unknown')}")

    # List available signals
    signals = decoder.list_signals()
    print(f"\nAvailable signals ({len(signals)}):")
    for name in signals:
        info = decoder.analyze(name)
        print(f"  - {name}: {info['dimensions']}d, norm={info['norm']:.4f}")

    # Interactive query mode
    if decoder.method:
        print(f"\nQuery mode enabled ({decoder.method})")
        print("Enter queries to test similarity, or 'quit' to exit.\n")

        while True:
            try:
                query = input("Query> ").strip()
                if query.lower() in ('quit', 'exit', 'q'):
                    break
                if not query:
                    continue

                results = decoder.query(query)
                print("Results:")
                for name, sim in results:
                    print(f"  {name}: {sim:.4f}")
                print()

            except (KeyboardInterrupt, EOFError):
                break
    else:
        print("\nNote: Query mode disabled (no encoder available)")

    print("\nDecoder session ended.")


if __name__ == "__main__":
    main()
