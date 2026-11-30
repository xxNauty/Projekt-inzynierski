# Kontener Dockera symulujący panel sterowania serwerem (Honeypot)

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
}
```

