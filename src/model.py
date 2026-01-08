from src.feature_engineering import hashed_bucket

def predict(payload: dict) -> dict:
    """
    Simple serving logic to simulate a prediction service.
    """
    user_id = str(payload.get("user_id", "unknown"))
    bucket = hashed_bucket(user_id, num_buckets=100)
    score = bucket / 99.0

    return {
        "prediction": int(score > 0.5),
        "score": float(score)
    }