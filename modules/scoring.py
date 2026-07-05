def calculate_overall_score(similarity_score, audio_features):
    """
    Calculate the overall score based on semantic similarity
    and audio features.
    """

    # Semantic score (80%)
    semantic_score = similarity_score * 0.80

    # Audio score (20%)
    audio_score = 20

    # Penalize if speech is too short
    if audio_features.get("duration", 0) < 10:
        audio_score -= 5

    # Penalize if voice energy is too low
    if audio_features.get("rms_energy", 0) < 0.02:
        audio_score -= 5

    overall_score = semantic_score + audio_score

    return round(max(0, min(overall_score, 100)), 2)