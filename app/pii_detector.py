import re
import spacy

nlp = spacy.load('en_core_web_sm')

# Regex patterns for PII
PHONE_PATTERN = re.compile(r'\b(\+91[\-\s]?)?[6-9]\d{9}\b')
EMAIL_PATTERN = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
DOB_PATTERN = re.compile(r'\b(\d{1,2}[\/\-]\d{1,2}[\/\-]\d{2,4})\b')
AADHAAR_PATTERN = re.compile(r'\b\d{4}\s?\d{4}\s?\d{4}\b')
PAN_PATTERN = re.compile(r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b')

def detect_pii(text):
    entities = []

    # Regex based detection
    for match in PHONE_PATTERN.finditer(text):
        entities.append({'type': 'PHONE', 'value': match.group(), 'start': match.start(), 'end': match.end()})

    for match in EMAIL_PATTERN.finditer(text):
        entities.append({'type': 'EMAIL', 'value': match.group(), 'start': match.start(), 'end': match.end()})

    for match in DOB_PATTERN.finditer(text):
        entities.append({'type': 'DOB', 'value': match.group(), 'start': match.start(), 'end': match.end()})

    for match in AADHAAR_PATTERN.finditer(text):
        entities.append({'type': 'AADHAAR', 'value': match.group(), 'start': match.start(), 'end': match.end()})

    for match in PAN_PATTERN.finditer(text):
        entities.append({'type': 'PAN', 'value': match.group(), 'start': match.start(), 'end': match.end()})

    # spaCy NER detection
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ in ['PERSON', 'GPE', 'LOC', 'ORG']:
            entities.append({'type': ent.label_, 'value': ent.text, 'start': ent.start_char, 'end': ent.end_char})

    return entities