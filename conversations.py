from datetime import datetime
import db


def now_stamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def create_thread(title=None, companion_profile="mx_goo"):
    created_at = now_stamp()
    updated_at = created_at
    return db.create_conversation_thread_db(
        title=title,
        companion_profile=companion_profile,
        created_at=created_at,
        updated_at=updated_at,
    )


def add_message(thread_id, role, content):
    if not isinstance(thread_id, int):
        return False

    if role not in ("user", "assistant", "system", "note"):
        return False

    if not isinstance(content, str) or not content.strip():
        return False

    created_at = now_stamp()
    return db.add_message_db(
        thread_id=thread_id,
        role=role,
        content=content.strip(),
        created_at=created_at,
    )


def get_thread(thread_id):
    if not isinstance(thread_id, int):
        return None
    return db.get_conversation_thread_db(thread_id)


def get_messages(thread_id, limit=20):
    if not isinstance(thread_id, int):
        return []
    return db.get_messages_for_thread_db(thread_id, limit=limit)


def format_thread(thread):
    if not thread:
        return "Thread not found."

    title = thread["title"] or "(untitled)"
    return (
        f"[{thread['id']}] {title} | "
        f"Companion: {thread['companion_profile']} | "
        f"Status: {thread['status']} | "
        f"Updated: {thread['updated_at']}"
    )


def format_message(message):
    return f"[{message['id']}] {message['created_at']} | {message['role']}: {message['content']}"


def view_thread_messages(thread_id, limit=20):
    thread = get_thread(thread_id)
    if not thread:
        return "Thread not found."

    messages = get_messages(thread_id, limit=limit)

    lines = [format_thread(thread), ""]
    if not messages:
        lines.append("No messages found.")
    else:
        lines.extend(format_message(message) for message in messages)

    return "\n".join(lines)

def add_thread_tag(thread_id, tag):
    if not isinstance(thread_id, int):
        return False

    if not isinstance(tag, str) or not tag.strip():
        return False

    created_at = now_stamp()
    return db.add_conversation_tag_db(
        thread_id=thread_id,
        tag=tag.strip().lower(),
        created_at=created_at,
    )

def get_thread_tags(thread_id):
    if not isinstance(thread_id, int):
        return []
    return db.get_tags_for_thread_db(thread_id)


def find_threads_by_tag(tag):
    if not isinstance(tag, str) or not tag.strip():
        return []
    return db.get_threads_by_tag_db(tag.strip().lower())