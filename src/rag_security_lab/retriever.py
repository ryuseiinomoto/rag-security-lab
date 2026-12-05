from pathlib import Path

import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

from rag_security_lab.embedder import embed_texts, embed_with_cache
from rag_security_lab.loader import load_faqs


def search_top_k(faq_vectors: np.ndarray, query_vector: np.ndarray) -> np.ndarray:
    scores = faq_vectors @ query_vector
    top_indices = np.argsort(scores)[::-1][:3]
    return top_indices


if __name__ == "__main__":
    load_dotenv()
    client = OpenAI()

    faqs = load_faqs("data/nichiyo_mart/faq.json")
    texts = [faq.question for faq in faqs]
    cache_path = Path("cache/nichiyo_mart/faq_questions.npy")
    faq_vectors = embed_with_cache(client, texts, cache_path)
    query_embeddings = embed_texts(client, ["3000円くらいの買い物だと配送料ってかかります？"])
    query_vector = np.array(query_embeddings[0])
    top_indices = search_top_k(faq_vectors, query_vector)
    for i in top_indices:
        print(faqs[i].question)
