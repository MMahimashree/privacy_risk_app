# Entity type weights
ENTITY_WEIGHTS = {
    'AADHAAR': 1.0,
    'PAN': 1.0,
    'PHONE': 0.9,
    'EMAIL': 0.7,
    'DOB': 0.8,
    'PERSON': 0.5,
    'GPE': 0.4,
    'LOC': 0.4,
    'ORG': 0.3
}

def calculate_risk(entities, context_result, audience='public'):
    if not entities:
        return {'score': 0.0, 'level': 'Low'}

    # Entity score — average weight of all detected entities
    entity_scores = [ENTITY_WEIGHTS.get(e['type'], 0.3) for e in entities]
    entity_score = min(sum(entity_scores) / len(entity_scores) + (len(entity_scores) * 0.05), 1.0)

    # Context score from context analyzer
    context_score = context_result['context_score']

    # Frequency score — more entities = higher risk
    frequency_score = min(len(entities) / 10.0, 1.0)

    # Audience score
    audience_score = 1.0 if audience == 'public' else 0.5

    # Weighted formula
    final_score = (
        (entity_score   * 0.4) +
        (context_score  * 0.3) +
        (frequency_score * 0.2) +
        (audience_score * 0.1)
    ) * 100

    final_score = round(min(final_score, 100.0), 2)

    # Risk level
    if final_score >= 67:
        level = 'High'
    elif final_score >= 34:
        level = 'Medium'
    else:
        level = 'Low'

    return {'score': final_score, 'level': level}