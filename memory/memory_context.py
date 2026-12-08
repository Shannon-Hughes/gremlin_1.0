import db
from datetime import datetime

# memory_context stores active, category-tagged user context
# that may be useful for future planning or LLM retrieval.

def add_memory_db(category, content):
    today = datetime.now().strftime("%Y-%m-%d")
    if not isinstance(category, str) or not category.strip():
        return False
    if not isinstance(content, str) or not content.strip():
        return False
    db.add_memory_context_db(category.strip(), content.strip(), created_at=today, updated_at=today)
    return True


def update_memory_db(memory_id, new_content):
    today = datetime.now().strftime("%Y-%m-%d")
    if not isinstance(memory_id, int):
        return False
    if not isinstance(new_content, str) or not new_content.strip():
        return False
    return db.update_memory_context_db(memory_id, new_content.strip(), updated_at=today)


def view_memory_db(category=None):
    if category:
        memories = db.get_memory_context_by_category_db(category.strip())
    else:
        memories = db.get_all_memory_context_db()
    return "\n".join(format_memory(memory) for memory in memories) if memories else "No memories found."


def get_recent_memory_context(limit=5):
    memories = db.get_active_memory_context_db()
    return memories[:limit]


def format_memory_block(limit=5):
    memories = get_recent_memory_context(limit)

    if not memories:
        return "No saved memory context."

    lines = []
    for memory in memories:
        lines.append(f"- [{memory['category']}] {memory['content']}")

    return "\n".join(lines)


def format_memory(memory):
    return f"ID: {memory['id']} | Category: {memory['category']} | Content: {memory['content']} | Created At: {memory['created_at']} | Updated At: {memory['updated_at']}"

def memory_id_exists(memory_id):
    memories = db.get_all_memory_context_db()
    return any(memory["id"] == memory_id for memory in memories)