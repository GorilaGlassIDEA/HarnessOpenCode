# Подготовка и запуск проекта

Инструкция для macOS. Выполняй команды в терминале из папки проекта `open-code-harness`, где находится `test.py`.

## Первый запуск

1. Создай виртуальное окружение:

   ```bash
   python3 -m venv .venv
   ```

2. Активируй его:

   ```bash
   source .venv/bin/activate
   ```

   В начале строки терминала появится `(.venv)`.

3. Установи библиотеки:

   ```bash
   python -m pip install openai python-dotenv
   ```

4. Создай рядом с `test.py` файл `.env` и запиши в него API-ключ:

   ```env
   API_KEY=твой_ключ
   ```

   Файл `.env` скрыт. Чтобы увидеть его в терминале, выполни:

   ```bash
   ls -a
   ```

5. Запусти скрипт:

   ```bash
   python test.py
   ```

## Последующие запуски

Перейди в папку проекта, активируй уже созданное окружение и запусти скрипт:

```bash
source .venv/bin/activate
python test.py
```

Заново создавать окружение и устанавливать библиотеки не нужно, если они уже установлены.

## Загрузка ключа в Python

Если скрипт ещё не загружает `.env`, добавь в него:

```python
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")
api_key = os.environ["API_KEY"]
```

Добавь `.env` и `.venv/` в `.gitignore`, чтобы не отправить ключ и окружение в репозиторий.