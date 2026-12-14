import os
from typing import List
from google.cloud import language
from google.oauth2 import service_account


dirname = os.path.dirname(__file__)
key_file_path = os.path.abspath(os.path.join(
    dirname, '..', '..', 'service_account_key.json'))
credentials = service_account.Credentials.from_service_account_file(
    key_file_path)


def get_text_sentiment(text:str) -> str:
    client = language.LanguageServiceClient.from_service_account_file(
        key_file_path)
    document = language.Document(
        content=text, type_=language.Document.Type.PLAIN_TEXT)

    response = client.analyze_sentiment(document=document)

    sentiment = response.document_sentiment
    score = sentiment.score
    magnitude = sentiment.magnitude

    if score >= 0.6 and magnitude >= 1.0:
        return "Clearly Positive"
    elif score <= -0.6 and magnitude >= 1.0:
        return "Clearly Negative"
    elif -0.3 < score < 0.3:
        return "Mixed"
    else:
        return "Neutral"


def get_text_entities(text:str) -> List:
    client = language.LanguageServiceClient.from_service_account_file(
        key_file_path)
    document = language.Document(
        content=text, type_=language.Document.Type.PLAIN_TEXT)

    response = client.analyze_entities(document=document)

    results = [{
        'name': entity.name,
        'type': entity.type_.name,
        'salience': f"{entity.salience:.1%}",
        'wikipedia_url': entity.metadata.get("wikipedia_url", "-"),
        'mid': entity.metadata.get("mid", "-"),
    } for entity in response.entities]

    return results