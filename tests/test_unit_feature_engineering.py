from src.feature_engineering import hashed_bucket

def test_hashed_bucket_is_deterministic():
    first = hashed_bucket("user_123", 100)
    second = hashed_bucket("user_123", 100)
    assert first == second

def test_hashed_bucket_output_range():
    result = hashed_bucket("any_user", 50)
    assert 0 <= result < 50