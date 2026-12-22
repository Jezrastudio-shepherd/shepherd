def serializable_answers(answers_map):
    """
    Serializes the copier answers map into a python dict.
    """
    combined = answers_map.combined
    return {
        key: value
        for key, value in combined.items()
        if not key.startswith("_") and not callable(value)
    }