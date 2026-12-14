# Локальное тестирование GigaChat через Cloud.ru

Ниже приведены два способа отправить тестовый запрос: через Python или через curl. Команды рассчитаны на macOS и выполняются в терминале из папки проекта.

## Вариант 1. Python

Создай виртуальное окружение, активируй его и установи библиотеки:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install openai python-dotenv
```

Создай рядом с `test.py` файл `.env` с ключом Cloud.ru:

```env
API_KEY=твой_ключ
```

Запусти пример:

```bash
python test.py
```

При следующих запусках достаточно активировать окружение и запустить скрипт:

```bash
source .venv/bin/activate
python test.py
```

## Вариант 2. curl

Для проверки без установки библиотек Python введи ключ в терминале, затем отправь запрос:

```zsh
read -s 'API_KEY?API-ключ Cloud.ru: '
echo
curl --fail-with-body --silent --show-error \
  https://foundation-models.api.cloud.ru/v1/chat/completions \
  -H "Authorization: Bearer $API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"GigaChat/GigaChat-4-708B-A41","messages":[{"role":"user","content":"Как написать хороший код?"}],"max_tokens":2500,"temperature":0.5,"presence_penalty":0,"top_p":0.95,"provider":{"sort":"price"}}'
unset API_KEY
```

Ввод ключа не отображается на экране. Команда `read` в этом примере предназначена для стандартной оболочки macOS zsh. Ответ придёт в формате JSON.

Не добавляй ключ в Git: файл `.env` уже указан в `.gitignore`. Запросы к API могут быть платными.
