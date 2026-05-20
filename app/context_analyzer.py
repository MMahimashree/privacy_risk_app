# Context sensitivity keywords
SENSITIVE_KEYWORDS = [
    'call me', 'contact me', 'reach me', 'my number', 'my email',
    'my address', 'i live', 'my location', 'find me', 'home address',
    'personal', 'private', 'urgent', 'help me', 'my dob', 'my birthday',
    'my aadhaar', 'my pan', 'my id', 'bank account', 'otp', 'password'
]

NON_SENSITIVE_KEYWORDS = [
    'business', 'office', 'company', 'work email', 'support',
    'customer care', 'helpline', 'official', 'public', 'contact us',
    'our address', 'visit us', 'store location'
]

def analyze_context(text, entities):
    text_lower = text.lower()
    context_score = 0.5  # default neutral

    sensitive_hits = sum(1 for kw in SENSITIVE_KEYWORDS if kw in text_lower)
    non_sensitive_hits = sum(1 for kw in NON_SENSITIVE_KEYWORDS if kw in text_lower)

    if sensitive_hits > non_sensitive_hits:
        context_score = 0.8
        context_label = 'sensitive'
    elif non_sensitive_hits > sensitive_hits:
        context_score = 0.2
        context_label = 'non-sensitive'
    else:
        context_score = 0.5
        context_label = 'neutral'

    # Boost score for high risk entity types
    high_risk_types = ['AADHAAR', 'PAN', 'PHONE', 'DOB']
    for entity in entities:
        if entity['type'] in high_risk_types:
            context_score = min(context_score + 0.1, 1.0)

    return {
        'context_score': context_score,
        'context_label': context_label,
        'sensitive_hits': sensitive_hits
    }