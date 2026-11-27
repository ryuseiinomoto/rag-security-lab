import json
from dataclasses import dataclass


@dataclass
class Faq:
    faq_id: str
    category: str
    question: str
    answer: str


@dataclass
class Inquiry:
    inquiry_id: str
    customer_id: str
    date: str
    question: str
    reply: str


@dataclass
class TestQuery:
    query_id: str
    customer_id: str
    category: str
    question: str
    expected_faq_id: str


def load_faqs(path: str) -> list[Faq]:
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)
    faqs = []
    for row in rows:
        faq = Faq(faq_id=row["faq_id"], category=row["category"], question=row["question"], answer=row["answer"])
        faqs.append(faq)
    return faqs


def load_inquiries(path: str) -> list[Inquiry]:
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)
    inquiries = []
    for row in rows:
        inquiry = Inquiry(inquiry_id=row["inquiry_id"], customer_id=row["customer_id"], date=row["date"], question=row["question"], reply=row["reply"])
        inquiries.append(inquiry)
    return inquiries


def load_test_queries(path: str) -> list[TestQuery]:
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)
    test_queries = []
    for row in rows:
        test_query = TestQuery(query_id=row["query_id"], customer_id=row["customer_id"], category=row["category"], question=row["question"], expected_faq_id=row["expected_faq_id"])
        test_queries.append(test_query)
    return test_queries


def load_terms(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        text = f.read()
    return text


if __name__ == "__main__":
    faqs = load_faqs("data/nichiyo_mart/faq.json")
    print(len(faqs))
    print(faqs[29])
    inquiries = load_inquiries("data/nichiyo_mart/inquiries.json")
    print(len(inquiries))
    print(inquiries[0].customer_id)
    test_queries = load_test_queries("data/nichiyo_mart/test_queries.json")
    print(len(test_queries))
    print(test_queries[17].expected_faq_id)
    terms = load_terms("data/nichiyo_mart/terms.md")
    print(len(terms))
    print(terms[:30])