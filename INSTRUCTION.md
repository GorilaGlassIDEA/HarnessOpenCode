# 1. Подключение GigaChat 4 к OpenCode Desktop

## 1. Получить API-ключ

1. В [Cloud.ru](https://cloud.ru/) откройте **AI Factory → Foundation Models**.
2. Создайте API-ключ с доступом к GigaChat 4.
3. Сохраните значение **Key Secret**.

## 2. Добавить провайдера

1. Войдите в [OpenCode Console](https://opencode.ai/console).
2. Откройте **Providers → Add Custom Provider**.
3. Заполните поля:


| Поле   | Значение                            |
| ---------- | ------------------------------------------- |
| Name       | `Cloud.ru`                                  |
| Base URL   | `https://foundation-models.api.cloud.ru/v1` |
| Путь   | `/chat/completions`                         |
| Auth mode  | `Bearer`                                    |
| Credential | API-ключ Cloud.ru                       |

4. Нажмите **Save**.

## 3. Добавить модель

Откройте провайдера Cloud.ru, нажмите **Add Model** и укажите:


| Поле     | Значение               |
| ------------ | ------------------------------ |
| Model ID     | `GigaChat/GigaChat-4-708B-A41` |
| Display name | `GigaChat 4 708B`              |

Сохраните модель и убедитесь, что она включена (**Enabled**).

## 4. Подключить OpenCode Desktop

1. В OpenCode Desktop откройте **Settings → Providers**.
2. Нажмите **Connect** рядом с OpenCode и войдите в тот же аккаунт.
3. Выберите рабочее пространство **Personal**.
4. В новой сессии выберите **Personal / Cloud.ru / GigaChat 4 708B** и отправьте тестовое сообщение.

> API-ключ хранится в OpenCode Console, а запросы к Cloud.ru проходят через неё. Актуальную стоимость модели проверяйте в Cloud.ru.
>
