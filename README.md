# Notes API (AWS Lambda + DynamoDB + API Gateway)

Prosta aplikacja serverless w Pythonie, umożliwiająca zarządzanie notatkami (CRUD).

## Funkcjonalności
- Dodawanie notatki (`POST /notes`)
- Pobieranie wszystkich notatek (`GET /notes`)
- Pobieranie jednej notatki (`GET /notes/{id}`)
- Usuwanie notatki (`DELETE /notes/{id}`)

## Wykorzystane technologie
- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- AWS SAM (Serverless Application Model)
- Python 3.9

## Instrukcja uruchomienia

1. Zainstaluj [AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html).
2. Sklonuj repozytorium i wejdź do katalogu projektu:
   ```bash
   git clone <twoje-repozytorium>
   cd notes-api
   ```
3. Zbuduj aplikację:
   ```bash
   sam build
   ```
4. Uruchom lokalnie:
   ```bash
   sam local start-api
   ```
   Teraz API działa pod `http://127.0.0.1:3000`
5. Wdróż do AWS:
   ```bash
   sam deploy --guided
   ```

## Testowanie
```bash
pytest tests/
```

