## Etap 1. Przygotowanie środowiska i struktury projektu
### Cel
Przygotowanie kompletnego środowiska deweloperskiego opartego na Dockerze, umożliwiającego niezależne uruchamianie i rozwijanie poszczególnych komponentów aplikacji.
### Zadania
- [x] **1.1** Utworzenie repozytorium Git.
- [x] **1.2** Przygotowanie struktury katalogów projektu.
- [x] **1.3** Przygotowanie pliku `docker-compose.yml`.
- [x] **1.4** Przygotowanie pliku `.env` do konfiguracji aplikacji.
- [x] **1.5** Przygotowanie pliku `.gitignore`.
- [x] **1.6** Konfiguracja kontenera PostgreSQL.
- [x] **1.7** Konfiguracja kontenera backendu Python.
- [x] **1.8** Konfiguracja kontenera frontendu.
- [x] **1.9** Utworzenie wspólnej sieci Docker dla kontenerów.
- [x] **1.10** Sprawdzenie poprawności uruchamiania całego środowiska.
### Kryteria ukończenia
- [x] Wszystkie podstawowe kontenery uruchamiają się za pomocą jednej komendy Docker Compose.
- [x] Kontenery mogą komunikować się ze sobą w ramach utworzonej sieci Docker.
- [x] Backend może nawiązać połączenie z bazą PostgreSQL.
- [x] Konfiguracja aplikacji jest przechowywana w zmiennych środowiskowych.
- [x] Repozytorium nie zawiera haseł, tokenów ani innych poufnych danych.
- [x] Środowisko można odtworzyć na innym komputerze na podstawie repozytorium i dokumentacji.

---
## Etap 2. Podstawy backendu
### Cel
Utworzenie podstawowej architektury backendu w Pythonie, zapewniającej komunikację HTTP, obsługę bazy danych, konfigurację aplikacji oraz mechanizm migracji schematu.
### Zadania
- [x] **2.1** Utworzenie aplikacji FastAPI.
- [x] **2.2** Przygotowanie konfiguracji aplikacji z wykorzystaniem zmiennych środowiskowych.
- [x] **2.3** Konfiguracja SQLAlchemy.
- [x] **2.4** Konfiguracja Alembic do migracji bazy danych.
- [x] **2.5** Przygotowanie podstawowych modeli danych.
- [x] **2.6** Przygotowanie mechanizmu obsługi błędów.
- [x] **2.7** Utworzenie endpointu `/health`.
- [ ] **2.8** Konfiguracja dokumentacji API (Swagger / OpenAPI).
### Kryteria ukończenia
- [ ] Backend uruchamia się poprawnie w kontenerze Docker.
- [ ] Endpoint `/health` zwraca prawidłową odpowiedź.
- [ ] Backend może odczytywać i zapisywać dane w PostgreSQL.
- [ ] Migracje Alembic pozwalają utworzyć i aktualizować schemat bazy danych.
- [ ] Dokumentacja API jest dostępna przez Swagger UI.
- [ ] Błędy API są zwracane w ujednoliconym formacie.
- [ ] Konfiguracja aplikacji nie jest na stałe zapisana w kodzie.

---
## Etap 3. Uwierzytelnianie i autoryzacja
### Cel
Implementacja bezpiecznego systemu logowania, zarządzania sesjami oraz kontroli dostępu do funkcjonalności aplikacji na podstawie ról użytkowników.
### Zadania
- [ ] **3.1** Przygotowanie modelu użytkownika.
- [ ] **3.2** Przygotowanie pliku `accounts.json` z początkowymi kontami.
- [ ] **3.3** Implementacja hashowania haseł przy użyciu Argon2.
- [ ] **3.4** Implementacja synchronizacji kont z `accounts.json` do bazy danych.
- [ ] **3.5** Utworzenie endpointu logowania.
- [ ] **3.6** Implementacja generowania tokenów JWT.
- [ ] **3.7** Implementacja odświeżania i unieważniania tokenów.
- [ ] **3.8** Implementacja systemu ról użytkowników (RBAC).
- [ ] **3.9** Zabezpieczenie endpointów zgodnie z uprawnieniami użytkownika.
- [ ] **3.10** Implementacja ograniczenia liczby prób logowania (rate limiting).
- [ ] **3.11** Implementacja historii logowań.
- [ ] **3.12** Rejestrowanie adresów IP i metod logowania.
- [ ] **3.13** Implementacja obsługi sesji użytkownika po stronie backendu.
### Kryteria ukończenia
- [ ] Użytkownik może zalogować się przy użyciu poprawnego loginu i hasła.
- [ ] Niepoprawne dane logowania powodują odrzucenie próby uwierzytelnienia.
- [ ] Hasła są przechowywane wyłącznie w postaci bezpiecznych hashy.
- [ ] System poprawnie rozpoznaje role `user` i `admin`.
- [ ] Użytkownik z rolą `user` nie może wykonywać operacji administracyjnych, nawet przez bezpośrednie wywołanie API.
- [ ] Użytkownik z rolą `admin` ma dostęp do wszystkich dozwolonych funkcjonalności.
- [ ] System obsługuje wygaśnięcie i unieważnienie sesji.
- [ ] Próby logowania są zapisywane wraz z adresem IP i metodą logowania.
- [ ] Ograniczenie liczby prób logowania działa zgodnie z konfiguracją.

---
## Etap 4. Podstawy frontendu
### Cel
Utworzenie interfejsu użytkownika aplikacji, obejmującego ekran logowania, główny układ panelu administracyjnego oraz nawigację pomiędzy poszczególnymi modułami.
### Zadania
- [ ] **4.1** Utworzenie aplikacji React z TypeScript.
- [ ] **4.2** Konfiguracja Tailwind CSS.
- [ ] **4.3** Konfiguracja React Router.
- [ ] **4.4** Przygotowanie głównego układu aplikacji.
- [ ] **4.5** Implementacja bocznego menu nawigacyjnego.
- [ ] **4.6** Implementacja górnego paska aplikacji.
- [ ] **4.7** Przygotowanie ekranu logowania.
- [ ] **4.8** Dodanie nagłówka „Panel administracyjny serwera”.
- [ ] **4.9** Wyświetlanie nazwy serwera.
- [ ] **4.10** Integracja frontendu z backendem.
- [ ] **4.11** Implementacja obsługi sesji i tokenów.
- [ ] **4.12** Implementacja zabezpieczonych tras.
- [ ] **4.13** Obsługa uprawnień użytkowników po stronie interfejsu.
- [ ] **4.14** Przygotowanie pustych widoków wszystkich zakładek.
### Kryteria ukończenia
- [ ] Frontend uruchamia się poprawnie w kontenerze Docker.
- [ ] Użytkownik może przejść przez proces logowania.
- [ ] Po zalogowaniu wyświetlany jest główny panel aplikacji.
- [ ] Interfejs zawiera menu nawigacyjne i wszystkie zaplanowane zakładki.
- [ ] Nazwa serwera jest pobierana z konfiguracji.
- [ ] Widoki są odpowiednio ograniczane w zależności od roli użytkownika.
- [ ] Próba wejścia na zabezpieczoną stronę bez aktywnej sesji przekierowuje do logowania.
- [ ] Frontend poprawnie komunikuje się z backendem.

---
## Etap 5. Simulation Engine – symulacja parametrów sprzętowych
### Cel
Opracowanie niezależnego komponentu odpowiedzialnego za generowanie realistycznych, zmieniających się w czasie parametrów sprzętowych symulowanego serwera.
### Zadania
- [ ] **5.1** Przygotowanie modelu konfiguracji sprzętowej serwera.
- [ ] **5.2** Implementacja generatora konfiguracji sprzętowej.
- [ ] **5.3** Losowanie liczby wątków procesora spośród wartości 8, 16, 32 i 64.
- [ ] **5.4** Losowanie całkowitej pamięci RAM spośród wartości 8, 16, 24, 32, 64, 128 i 256 GB.
- [ ] **5.5** Losowanie pojemności dysku.
- [ ] **5.6** Zapisywanie konfiguracji sprzętowej w bazie danych.
- [ ] **5.7** Zapewnienie trwałości konfiguracji po ponownym uruchomieniu aplikacji.
- [ ] **5.8** Implementacja symulacji obciążenia procesora.
- [ ] **5.9** Symulacja obciążenia poszczególnych wątków procesora.
- [ ] **5.10** Obliczanie średniego obciążenia procesora.
- [ ] **5.11** Implementacja symulacji wykorzystania pamięci RAM.
- [ ] **5.12** Implementacja symulacji wykorzystania dysku.
- [ ] **5.13** Implementacja symulacji temperatury procesora.
- [ ] **5.14** Powiązanie temperatury procesora z jego obciążeniem.
- [ ] **5.15** Uwzględnienie bezwładności zmian temperatury.
- [ ] **5.16** Losowanie liczby wentylatorów z zakresu 2–8.
- [ ] **5.17** Implementacja symulacji prędkości obrotowej wentylatorów (RPM).
- [ ] **5.18** Powiązanie prędkości wentylatorów z temperaturą procesora.
- [ ] **5.19** Implementacja licznika czasu pracy serwera (uptime).
- [ ] **5.20** Przygotowanie modelu aktualnego stanu serwera.
- [ ] **5.21** Zapisywanie historii pomiarów.
- [ ] **5.22** Implementacja cyklicznej aktualizacji parametrów.
- [ ] **5.23** Uruchomienie Simulation Engine jako osobnego kontenera.
### Kryteria ukończenia
- [ ] Konfiguracja sprzętowa jest generowana podczas pierwszego uruchomienia i zapisywana w bazie danych.
- [ ] Ponowne uruchomienie aplikacji nie powoduje losowania nowej konfiguracji sprzętowej.
- [ ] Wszystkie wymagane parametry sprzętowe są dostępne przez API.
- [ ] Parametry zmieniają się cyklicznie bez konieczności odświeżania całej aplikacji.
- [ ] Obciążenie procesora, temperatura i prędkość wentylatorów są ze sobą logicznie powiązane.
- [ ] Temperatura reaguje na zmiany obciążenia z uwzględnieniem bezwładności.
- [ ] Wartości RAM i dysku pozostają w dopuszczalnych zakresach.
- [ ] Historia pomiarów jest zapisywana i możliwa do odczytania.
- [ ] Simulation Engine działa niezależnie od procesu backendu i frontendu.
- [ ] Restart kontenera nie powoduje utraty zapisanej konfiguracji sprzętowej.

---
## Etap 6. Infrastructure Engine – symulacja infrastruktury
### Cel
Utworzenie komponentu odpowiedzialnego za odwzorowanie infrastruktury sieciowej i usługowej serwera, w tym interfejsów sieciowych, portów, usług oraz kontenerów.
### Zadania
- [ ] **6.1** Przygotowanie modelu interfejsów sieciowych.
- [ ] **6.2** Generowanie interfejsów sieciowych.
- [ ] **6.3** Przypisywanie adresów IP, masek i bram.
- [ ] **6.4** Przygotowanie modelu usług sieciowych.
- [ ] **6.5** Przypisywanie usług do portów.
- [ ] **6.6** Implementacja symulacji statusów HTTP.
- [ ] **6.7** Przygotowanie modelu kontenerów Docker.
- [ ] **6.8** Implementacja generatora przykładowych kontenerów.
- [ ] **6.9** Symulacja stanów kontenerów (running / stopped).
- [ ] **6.10** Implementacja symulowanego uruchamiania kontenerów.
- [ ] **6.11** Implementacja symulowanego zatrzymywania kontenerów.
- [ ] **6.12** Przygotowanie grafu zależności między usługami.
- [ ] **6.13** Implementacja symulacji awarii usług.
- [ ] **6.14** Uwzględnienie wpływu awarii na usługi zależne.
- [ ] **6.15** Uruchomienie Infrastructure Engine jako osobnego kontenera.
### Kryteria ukończenia
- [ ] Aplikacja wyświetla wygenerowane interfejsy sieciowe wraz z ich konfiguracją.
- [ ] Usługi posiadają przypisane porty i statusy.
- [ ] Statusy usług mogą zmieniać się w wyniku symulowanych awarii.
- [ ] Lista kontenerów jest dostępna przez API.
- [ ] Administrator może symulować uruchamianie i zatrzymywanie kontenerów.
- [ ] Użytkownik bez uprawnień administracyjnych nie może zmieniać stanów kontenerów.
- [ ] Awaria usługi może powodować zmianę statusu usług od niej zależnych.
- [ ] Dane infrastruktury pozostają spójne po ponownym uruchomieniu aplikacji.
- [ ] Komponent nie wymaga dostępu do rzeczywistego Docker Socket ani infrastruktury hosta.

---
## Etap 7. Database Engine – symulacja baz danych
### Cel
Opracowanie modułu symulującego bazy danych znajdujące się na serwerze. Moduł powinien umożliwiać przeglądanie, filtrowanie i modyfikowanie przykładowych danych biznesowych.
### Zadania
- [ ] **7.1** Przygotowanie modelu instancji baz danych.
- [ ] **7.2** Przygotowanie szablonów danych dla różnych typów serwerów (HR, Finance, IT, E-commerce).
- [ ] **7.3** Implementacja mechanizmu wyboru szablonu na podstawie nazwy serwera.
- [ ] **7.4** Integracja biblioteki Faker do generowania danych.
- [ ] **7.5** Implementacja generowania powiązanych ze sobą danych.
- [ ] **7.6** Przygotowanie osobnych schematów PostgreSQL dla symulowanych baz danych.
- [ ] **7.7** Implementacja API do przeglądania baz danych i tabel.
- [ ] **7.8** Implementacja paginacji wyników.
- [ ] **7.9** Implementacja filtrowania i wyszukiwania rekordów.
- [ ] **7.10** Implementacja dodawania rekordów.
- [ ] **7.11** Implementacja edycji rekordów.
- [ ] **7.12** Implementacja usuwania rekordów.
- [ ] **7.13** Ograniczenie operacji CRUD do dozwolonych tabel i kolumn.
- [ ] **7.14** Zabezpieczenie przed wykonywaniem dowolnych zapytań SQL z poziomu frontendu.
- [ ] **7.15** Implementacja dziennika operacji na danych (audit log).
### Kryteria ukończenia
- [ ] System generuje przykładowe bazy danych na podstawie wybranego szablonu.
- [ ] Generowane rekordy są logicznie powiązane i zachowują integralność relacyjną.
- [ ] Dane poszczególnych symulowanych baz są odseparowane od siebie.
- [ ] Użytkownik może przeglądać listę baz, tabel i rekordów.
- [ ] Paginacja i filtrowanie działają poprawnie.
- [ ] Administrator może dodawać, edytować i usuwać rekordy.
- [ ] Operacje CRUD są ograniczone do zdefiniowanych tabel i kolumn.
- [ ] Każda modyfikacja danych jest rejestrowana w dzienniku audytowym.
- [ ] Użytkownik z rolą `user` nie może wykonywać operacji modyfikujących dane.
- [ ] Dane pozostają dostępne po restarcie kontenerów.

---
## Etap 8. Event Engine – obsługa zdarzeń i alertów
### Cel
Implementacja centralnego mechanizmu wykrywania, rejestrowania i klasyfikowania zdarzeń występujących w symulowanym środowisku serwera.
### Zadania
- [ ] **8.1** Przygotowanie modelu zdarzenia.
- [ ] **8.2** Przygotowanie katalogu możliwych zdarzeń.
- [ ] **8.3** Implementacja rejestrowania zdarzeń w bazie danych.
- [ ] **8.4** Implementacja reguł wykrywania zdarzeń.
- [ ] **8.5** Implementacja wykrywania przegrzewania procesora.
- [ ] **8.6** Wykrywanie temperatury powyżej 80°C utrzymującej się przez określony czas.
- [ ] **8.7** Implementacja wykrywania nadmiernego obciążenia procesora.
- [ ] **8.8** Implementacja wykrywania wysokiego wykorzystania pamięci RAM.
- [ ] **8.9** Implementacja wykrywania zapełnienia dysku.
- [ ] **8.10** Implementacja wykrywania awarii kontenerów.
- [ ] **8.11** Implementacja wykrywania nieudanych prób logowania.
- [ ] **8.12** Implementacja wykrywania prób brute-force.
- [ ] **8.13** Przygotowanie poziomów ważności zdarzeń.
- [ ] **8.14** Implementacja agregowania powtarzających się zdarzeń.
- [ ] **8.15** Implementacja mechanizmu czułości alertowania.
- [ ] **8.16** Obsługa niskiej czułości – agregowanie nieudanych logowań do raportu dziennego.
- [ ] **8.17** Obsługa wysokiej czułości – generowanie alertu dla każdej próby logowania.
- [ ] **8.18** Zapewnienie zapisywania wszystkich zdarzeń niezależnie od ustawionej czułości.
- [ ] **8.19** Implementacja generowania raportów dziennych.
- [ ] **8.20** Uruchomienie Event Engine jako osobnego kontenera.
### Kryteria ukończenia
- [ ] Zdarzenia są wykrywane na podstawie zdefiniowanych reguł.
- [ ] Wszystkie wykryte zdarzenia są zapisywane w bazie danych.
- [ ] Zdarzenia posiadają datę, kategorię, poziom ważności i opis.
- [ ] System poprawnie wykrywa przekroczenie progów oraz zdarzenia wymagające utrzymania określonego stanu przez czas.
- [ ] Mechanizm czułości wpływa na sposób wysyłania powiadomień, a nie na rejestrowanie zdarzeń.
- [ ] Niska czułość powoduje agregowanie nieudanych logowań do raportu dziennego.
- [ ] Wysoka czułość powoduje generowanie alertu dla każdej nieudanej próby logowania.
- [ ] Raport dzienny zawiera podsumowanie zdarzeń z danego okresu.
- [ ] Event Engine może odbierać dane z pozostałych komponentów.
- [ ] Działanie mechanizmu wykrywania zdarzeń zostało potwierdzone testami.

---
## Etap 9. System powiadomień i komunikacja między komponentami
### Cel
Utworzenie niezależnego systemu komunikacji między komponentami aplikacji oraz mechanizmu wysyłania powiadomień o wykrytych zdarzeniach za pośrednictwem skonfigurowanych kanałów.
### Zadania
- [ ] **9.1** Przygotowanie konfiguracji RabbitMQ.
- [ ] **9.2** Dodanie RabbitMQ do środowiska Docker Compose.
- [ ] **9.3** Przygotowanie wspólnego formatu komunikatów.
- [ ] **9.4** Implementacja publikowania zdarzeń do kolejki.
- [ ] **9.5** Implementacja odbierania zdarzeń z kolejki.
- [ ] **9.6** Przygotowanie adaptera powiadomień e-mail.
- [ ] **9.7** Przygotowanie adaptera powiadomień przez zewnętrzne API / webhook.
- [ ] **9.8** Przygotowanie adaptera powiadomień przez RabbitMQ.
- [ ] **9.9** Przygotowanie opcjonalnego adaptera SMS.
- [ ] **9.10** Implementacja obsługi wielu kanałów powiadomień jednocześnie.
- [ ] **9.11** Konfiguracja kanałów powiadomień w pliku `.env`.
- [ ] **9.12** Implementacja ponawiania nieudanych wysyłek.
- [ ] **9.13** Przygotowanie historii wysłanych powiadomień.
- [ ] **9.14** Uruchomienie Notification Worker jako osobnego kontenera.
### Kryteria ukończenia
- [ ] Komponenty mogą wymieniać komunikaty za pośrednictwem RabbitMQ.
- [ ] Komunikaty posiadają ujednoliconą strukturę.
- [ ] Administrator może skonfigurować kanały powiadomień przez plik `.env`.
- [ ] System obsługuje wysyłanie powiadomień e-mail.
- [ ] System obsługuje wysyłanie powiadomień przez webhook.
- [ ] Opcjonalne kanały powiadomień mogą być aktywowane niezależnie.
- [ ] Możliwe jest jednoczesne korzystanie z kilku kanałów.
- [ ] Nieudane wysyłki są ponawiane zgodnie z ustaloną polityką.
- [ ] Historia wysyłek zawiera statusy i informacje o błędach.
- [ ] Notification Worker działa niezależnie od backendu głównego.

---
## Etap 10. Scenario Engine i integracja komponentów
### Cel
Utworzenie mechanizmu kontrolowanego uruchamiania scenariuszy symulujących typowe sytuacje awaryjne i incydenty bezpieczeństwa. Integracja wszystkich komponentów w jeden działający system.
### Zadania
- [ ] **10.1** Przygotowanie modelu scenariusza.
- [ ] **10.2** Implementacja ręcznego uruchamiania scenariuszy.
- [ ] **10.3** Implementacja scenariusza przegrzewania procesora.
- [ ] **10.4** Implementacja scenariusza brute-force.
- [ ] **10.5** Implementacja scenariusza awarii bazy danych.
- [ ] **10.6** Implementacja scenariusza nieoczekiwanej utraty zasilania.
- [ ] **10.7** Implementacja automatycznego uruchamiania scenariuszy.
- [ ] **10.8** Implementacja przywracania stanu po zakończeniu scenariusza.
- [ ] **10.9** Integracja scenariuszy z dashboardem.
- [ ] **10.10** Integracja Simulation Engine z Event Engine.
- [ ] **10.11** Integracja Infrastructure Engine z Event Engine.
- [ ] **10.12** Integracja Database Engine z Event Engine.
- [ ] **10.13** Implementacja komunikacji WebSocket dla aktualizacji na żywo.
- [ ] **10.14** Integracja WebSocket z dashboardem.
- [ ] **10.15** Implementacja symulowanego restartowania serwera.
- [ ] **10.16** Implementacja symulowanego wyłączania serwera.
### Kryteria ukończenia
- [ ] Administrator może uruchomić dostępne scenariusze z poziomu interfejsu.
- [ ] Scenariusze mogą być uruchamiane również automatycznie.
- [ ] Każdy scenariusz wywołuje odpowiednie zmiany w symulowanym środowisku.
- [ ] Zmiany wywołane scenariuszami są wykrywane przez Event Engine.
- [ ] Wykryte zdarzenia mogą powodować wysłanie powiadomień.
- [ ] Po zakończeniu scenariusza środowisko wraca do stanu początkowego, jeśli scenariusz przewiduje przywrócenie.
- [ ] Dashboard aktualizuje parametry bez konieczności ręcznego odświeżania strony.
- [ ] WebSocket zapewnia aktualizację danych w czasie rzeczywistym.
- [ ] Wszystkie komponenty współpracują ze sobą zgodnie z założoną architekturą.
- [ ] Scenariusze można wielokrotnie uruchamiać i odtwarzać w kontrolowanych warunkach.

---
## Etap 11. Testy, bezpieczeństwo i wdrożenie
### Cel
Weryfikacja poprawności działania całej aplikacji, sprawdzenie jej odporności na błędy oraz zabezpieczenie środowiska przed niepożądanym dostępem. Przygotowanie kompletnej dokumentacji projektu i wersji demonstracyjnej.
### Zadania
- [ ] **11.1** Przygotowanie testów jednostkowych dla Simulation Engine.
- [ ] **11.2** Przygotowanie testów jednostkowych dla Infrastructure Engine.
- [ ] **11.3** Przygotowanie testów jednostkowych dla Database Engine.
- [ ] **11.4** Przygotowanie testów jednostkowych dla Event Engine.
- [ ] **11.5** Przygotowanie testów jednostkowych dla Scenario Engine.
- [ ] **11.6** Przygotowanie testów uwierzytelniania.
- [ ] **11.7** Przygotowanie testów autoryzacji i RBAC.
- [ ] **11.8** Przygotowanie testów integracyjnych RabbitMQ.
- [ ] **11.9** Przygotowanie testów systemu powiadomień.
- [ ] **11.10** Przygotowanie testów scenariuszy awarii.
- [ ] **11.11** Sprawdzenie zachowania aplikacji po restarcie kontenerów.
- [ ] **11.12** Weryfikacja izolacji aplikacji od rzeczywistego hosta.
- [ ] **11.13** Weryfikacja braku dostępu do Docker Socket.
- [ ] **11.14** Weryfikacja braku konieczności używania trybu `privileged`.
- [ ] **11.15** Zabezpieczenie sekretów i zmiennych środowiskowych.
- [ ] **11.16** Ograniczenie uprawnień kontenerów.
- [ ] **11.17** Przygotowanie dokumentacji instalacji.
- [ ] **11.18** Przygotowanie dokumentacji API.
- [ ] **11.19** Przygotowanie dokumentacji architektury.
- [ ] **11.20** Przygotowanie scenariuszy demonstracyjnych na potrzeby projektu inżynierskiego.
### Kryteria ukończenia
- [ ] Wszystkie kluczowe moduły posiadają testy jednostkowe.
- [ ] Testy integracyjne potwierdzają poprawną komunikację między komponentami.
- [ ] Testy potwierdzają prawidłowe działanie uwierzytelniania i autoryzacji.
- [ ] Testy potwierdzają poprawne działanie mechanizmu wykrywania zdarzeń.
- [ ] Testy potwierdzają poprawne działanie kanałów powiadomień.
- [ ] Aplikacja zachowuje poprawność działania po ponownym uruchomieniu kontenerów.
- [ ] Dane wymagające trwałego przechowywania nie są tracone po restarcie.
- [ ] Aplikacja nie wymaga dostępu do rzeczywistego Docker Socket.
- [ ] Kontenery nie wymagają trybu `privileged`.
- [ ] Sekrety i dane uwierzytelniające nie są przechowywane bezpośrednio w kodzie.
- [ ] Uprawnienia kontenerów i dostęp do zasobów są ograniczone do niezbędnego minimum.
- [ ] Dokumentacja pozwala uruchomić aplikację na nowym środowisku.
- [ ] Dokumentacja opisuje architekturę, technologie i komunikację między komponentami.
- [ ] Przygotowano powtarzalne scenariusze demonstracyjne prezentujące najważniejsze funkcjonalności.
- [ ] Cała aplikacja działa poprawnie jako środowisko wielokontenerowe Docker Compose.