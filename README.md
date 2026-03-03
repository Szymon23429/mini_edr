mini\_edr



Prosty system monitorowania (EDR) w Pythonie, który śledzi:



\- Tworzenie procesów i ocenia ich ryzyko  

\- Połączenia sieciowe i ich status  

\- Zmiany w systemie (np. wpisy w autostarcie)  



Projekt jest przeznaczony do nauki i eksperymentów z monitorowaniem systemu.



---



Struktura projektu



mini\_edr/

├─ core.py

├─ heuristics.py

├─ config.py

├─ monitors/

│  ├─ \_\_init\_\_.py

│  ├─ process\_monitor.py

│  ├─ file\_monitor.py

│  ├─ persistence\_monitor.py

│  └─ network\_monitor.py

├─ cli.py

└─ README.md



---



Uruchomienie



1\. Sklonuj repozytorium:



git clone https://github.com/Szymon23429/mini\_edr.git

cd mini\_edr



2\. (Opcjonalnie) stwórz i aktywuj wirtualne środowisko:



python -m venv venv

source venv/bin/activate   # Linux/Mac

venv\\Scripts\\activate      # Windows



3\. Zainstaluj wymagane biblioteki (jeśli dodasz requirements.txt):



pip install -r requirements.txt



4\. Uruchom główny skrypt:



python core.py



---



Pliki i foldery



\- core.py – główny skrypt uruchamiający monitoring  

\- monitors/ – moduły monitorujące procesy, sieć, pliki i autostart  

\- heuristics.py – logika oceny ryzyka procesów  

\- config.py – konfiguracja projektu  

\- cli.py – (pusty, można dodać interfejs)  

\- \_\_init\_\_.py – pozwala traktować foldery jak pakiety Pythonowe  



---



Uwagi



\- Projekt nie powinien być używany w środowisku produkcyjnym – służy do nauki i eksperymentów.  

\- Dodaj .gitignore, aby nie commitować plików tymczasowych (\_\_pycache\_\_, venv/ itp.).

