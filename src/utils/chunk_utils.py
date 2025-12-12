MAX_CHARS = 1500  

def truncate_chunk(text: str):
    """Truncate long legal chunks to avoid LLM token overflow."""
    if len(text) > MAX_CHARS:
        return text[:MAX_CHARS] + "..."
    return text

def truncate_chunks(chunk_list):
    """Apply truncation to all chunks returned from Chroma."""
    trimmed = []
    for c in chunk_list:
        trimmed.append({
            "id": c.get("id"),
            "text": truncate_chunk(c.get("text", "")),
            "metadata": c.get("metadata", {})
        })
    return trimmed
