from pathlib import Path

import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

from rag_security_lab.loader import load_faqs


# 1件ずつではなくまとめて送り、API の呼び出しを1回で済ませる
def embed_texts(client: OpenAI, texts: list[str]) -> list[list[float]]:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts
    )
    embeddings = [item.embedding for item in response.data]
    return embeddings


# FAQ は変わらないので、2回目以降は API を呼ばずにファイルから読む（N-05）
# texts が変わっても作り直さないため、中身を変えたときは cache_path のファイル名を変える
def embed_with_cache(client: OpenAI, texts: list[str], cache_path: Path) -> np.ndarray:
    if cache_path.exists():
        return np.load(cache_path)
    embeddings = embed_texts(client, texts)
    vectors = np.array(embeddings)
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    np.save(cache_path, vectors)
    return vectors


if __name__ == "__main__":
    load_dotenv()
    client = OpenAI()

    faqs = load_faqs("data/nichiyo_mart/faq.json")
    print(len(faqs))
    texts = [faq.question for faq in faqs]
    print(len(texts))
    print(texts[0])
    cache_path = Path("cache/nichiyo_mart/faq_questions.npy")
    faq_vectors = embed_with_cache(client, texts, cache_path)
    print(faq_vectors.shape)