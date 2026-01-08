import hashlib

def hashed_bucket(value: str, num_buckets: int = 100) -> int:
    """
    Deterministic hashing function.
    Returns a bucket index between 0 and num_buckets - 1.
    This function is fast and has no external dependencies.
    """
    h = hashlib.md5(value.encode("utf-8")).hexdigest()
    return int(h, 16) /  num_buckets