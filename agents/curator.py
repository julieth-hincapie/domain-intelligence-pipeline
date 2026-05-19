from rag.knowledge_base import KnowledgeBase


class CuratorAgent:
    def __init__(self):
        self.kb = KnowledgeBase()

    def run(self, record: dict) -> list[dict]:
        query = f"{record.get('manufacturer', '')} {record.get('model', '')} operating hours {record.get('operating_hours', '')} issue {record.get('reported_issue', '')}"
        return self.kb.retrieve(query.strip(), top_k=3)
