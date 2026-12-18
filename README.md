# Kontener Dockera symulujący panel sterowania serwerem (Honeypot)
## Stack Technologiczny
- Wykresy: Recharts
- Ikony: Lucide React
- Walidacja danych: Pydantic
- ORM: SQLAlchemy
- Migracje bazy: Alembic
- Uwierzytelnianie: JWT + Argon2
- Zadania okresowe: APScheduler
- Testy backendu: Pytest
- Testy API: HTTPX
- Wysyłka e-mail: aiosmtplib
- Komunikacja RabbitMQ: aio-pika
## Języki programowania i frameworki
- Frontend: React + TypeScript
- Backend: Python (FastAPI)
- Bazy danych: PostgresSQL
## Rozkład konenerów
- backend
- frontend
- simulator (Generowanie parametrów serwera)
- event-engine (Obsługa zdarzeń i reguł alarmowania)
- notification-worker (Wysyłanie powiadomień o zdarzeniu)
- postgres
- rabbitmq
- redis


## Sposób uruchamiania
- zbiór kontenerów dockera
- w pliku `.env` definiowane będą:
    - sposób wysyłania alertów (możliwość wyboru jednej lub więcej opcji naraz, w przypadku braku wyboru domyślną opcją jest wiadomość email)
        - zewnętrzne API
            - adres URL na który ma być wysyłany alert
        - RabbitMQ
            - Rabbit lokalnie hostowany
        - E-mail
            - dane do logowania do emaila
        - SMS (do przemyślenia, bo może być ciężko przetestować)
            - dane do bramki SMS
    - "czułość" wykrywania alertów:
        - niska -> pojedyńcze, nieudane próby logowania nie wywołują alertów za każdym razem, jedynie zbiorczo raz dziennie leci informacja o ich ilości
        - wysoka -> każda próba, nawet nieudana wywołuje alarm
- dodatkowy plik `accounts.json` zawierający dane do logowania do logowania

```json
{
    "accounts":
	    [
	        {
	            "login": "admin",
	            "password": "admin",
	            "role": "user"
	        },
	        {
	            "login": "user123",
	            "password": "qweryy123",
	            "role": "admin"
	        }
	    ]
}
```

---
## Rangi kont
### User
- ranga tylko do podglądu statystyk (ekran główny), wszystkie zakładki z jego pozycji są wyszarzone
### Admin
- może wszystko

---
## Ekrany
### 1. Ekran logowania
- wyśrodkowany formularz logowania z polami `login`, `hasło` oraz przycisk zaloguj się
- nad formularzem napis `Panel administracyjny serwera` i nazwa serwera (np. `srv_001_hr_01`)
### 2. Panel główny (dostęp: admin -> pełny, user -> bez możliwości klikania przycisków na panelu sterowania (widzi je jako wyszarzone))
- panel sterowania
    -> przyciski wyłącz oraz reset
- statystyki serwera
    - obciążenie procentowe CPU -> jedna wartość średnia oraz wartości dla poszczególnych wątków (liczba wątków wybierana losowo przy starcie kontenera, możliwe wartości: 8, 16, 32, 64)
    - wykorzystanie pamięci ram -> wartość procentowa oraz pod spodem stosunek pamięć zajęta / pamięć całkowita (możliwe wartości ilości pamięci: 8, 16, 24, 32, 64, 128, 256)
    - wykorzystanie dysku -> wartość procentowa + stosunek zajęta / całkowita (wartość całkowita to losowa liczba terabajtów)
    - statystyki "środowiskowe" -> temperatura cpu (mniej więcej proporcjonalna do obciążenia), prędkość wentylatorów (od 2 do 8 wiatraków, dla każdego z osobna podana wartość), czas od ostatniego resetu
- okno z informacjami o problemach (90% czasu będzie w nim informacja, że wszystko jest ok, ale czasami może pojawić się błąd ze zdefiniowanej listy)
    - błędy typu: `overheating` (przy temperaturze CPU ponad 80*C przez dłuższy czas), `unexpected power loss` (symulujący błąd powstały przez nagłą utratę zasilania, w losowych momentach)
- historia logowania -> kto, kiedy, z jakiego adresu IP i w jaki sposób się logował (czy bezpośrednio czy po SSH) (ostatnie 3 logowania)
- data ostatniej pełnej kopii zapasowej, jeśli minęło więcej niż 7 dni to zamiast niej napis `Kopia zapasowa wymagana`
- lista zakładek po lewej stronie
### 3. Zakładka sieciowa
- lista interfejsów sieciowych
    - przy każdym:
        - adres IP
        - adres bramy
        - maska sieciowa
        - lista portów wystawionych na tym adresie
            - przy każdym z portów informacja o jego statusie (kod HTTP zwracany przez niego)
### 4. Zakładka Docker
- lista kontenerów na serwerze z podziałem na działające i wyłączone
- możliwość włączania i wyłączania konenerów z poziomu tej zakładki (TYLKO ADMIN)
- kliknięcie w informacje o kontenerze działającym przenosi do strony którą on wystawia (o ile jakąś wystawia)
### 5. Zakładka bazy danych
- podgląd baz danych
- możliwość modyfikacji rekordów
- zawartość losowa, ale powiązana ze sobą(jak serwer ma w nazwie hr to tabele powinny być powiązane z tym działem)


# Przypisy
- [Implementacja hashowania haseł](https://pylandschool.com/en/blog/article/python-bcrypt-passlib/)