# OpenCode Harness

Пример запроса к модели GigaChat через Cloud.ru Foundation Models с помощью библиотеки OpenAI для Python.

## Запуск на macOS

В терминале из папки проекта создайте виртуальное окружение и установите зависимости:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install openai python-dotenv
```

Создайте рядом с `test.py` файл `.env` и добавьте в него ключ Cloud.ru:

```env
API_KEY=ваш_ключ
```

Запустите пример:

```bash
python test.py
```

При следующем запуске достаточно активировать окружение командой `source .venv/bin/activate` и снова выполнить `python test.py`. Скрипт отправляет запрос к модели `GigaChat/GigaChat-4-708B-A41` и выводит ответ. Для запроса необходим доступ к API Cloud.ru; его использование может быть платным.

Файл `.env` содержит секрет и исключён из отслеживания Git.
