# 🚀 Free MTProto

> Автоматический агрегатор бесплатных MTProto-прокси для Telegram с публикацией на GitHub Pages.

<div align="center">

![](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![](https://img.shields.io/badge/GitHub%20Actions-automated-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![](https://img.shields.io/badge/license-MIT-green?style=flat-square)
![](https://img.shields.io/badge/GitHub%20Pages-live-brightgreen?style=flat-square&logo=github)

</div>

---

## 📖 О проекте

**Free MTProto** — это лёгкий и полностью автоматизированный проект, который собирает актуальные ссылки на MTProto-прокси для Telegram из публичных каналов и публикует их в виде удобного статического сайта.

Никаких серверов, никаких баз данных — только GitHub Actions, Python и GitHub Pages.

---

## ⚙️ Как это работает

**GitHub Actions** запускает скрипт каждые 30 минут (или вручную).

1. **`parser.py`** сканирует публичные веб-версии каналов из `channels.txt`.

2. Находит ссылки формата:

```bash
https://t.me/proxy?server=...&port=...&secret=...
```

3. Сохраняет до **50 самых свежих уникальных** прокси в `proxies.json`.

4. **`index.html`** читает JSON и отображает адаптивные карточки с кнопками подключения.

---

## 🗂️ Структура проекта

```text
.
├── .github/
│   └── workflows/
│       └── update-proxies.yaml   # CI/CD: автообновление прокси
├── channels.txt                  # Список Telegram-каналов-источников
├── index.html                    # Фронтенд (GitHub Pages)
├── parser.py                     # Парсер каналов
├── proxies.json                  # Результат парсинга
├── requirements.txt              # Python-зависимости
└── README.md
```

---

## 🛠️ Локальный запуск

Перед деплоем на GitHub рекомендуется проверить проект локально.

### 1. Требования

- **Python 3** — проверьте командой:

```bash
python --version
```

или

```bash
python3 --version
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Парсинг каналов

```bash
python parser.py
```

После выполнения в папке появится/обновится файл `proxies.json`.

### 4. Запуск локального сервера

```bash
python -m http.server 8000
```

Откройте в браузере: **[http://localhost:8000](http://localhost:8000/)**

---

## 🌐 Деплой на GitHub Pages

1. Форкните/клонируйте репозиторий.

2. Перейдите в **Settings → Pages**.

3. В разделе **Source** выберите ветку `main` и папку `/ (root)`.

4. Сохраните — сайт будет доступен по адресу:

```bash
https://<ваш-username>.github.io/<репозиторий>/
```

5. Убедитесь, что в `.github/workflows/update-proxies.yaml` включён workflow (вкладка **Actions**).

---

## ✏️ Настройка источников

Отредактируйте `channels.txt`, добавив по одному каналу на строку (без `@` и без `https://t.me/`):

```text
proxy_channel_1
proxy_channel_2
another_channel
```

Парсер автоматически подхватит изменения при следующем запуске.

---

## 🔄 Ручной запуск обновления

Перейдите в **Actions → Update Proxies → Run workflow** — прокси обновятся немедленно.

---

## 📋 Формат данных

Файл `proxies.json` содержит массив объектов:

```json
[
  {
    "server": "example.com",
    "port": 443,
    "secret": "ee1234567890abcdef...",
    "link": "https://t.me/proxy?server=example.com&port=443&secret=ee1234567890abcdef..."
  }
]
```

---

## 🔐 Безопасность

- Прокси публичные и предоставляются **как есть** — используйте на свой страх и риск.

- Не передавайте через такие прокси конфиденциальные данные.

- Проект не связан с Telegram и не гарантирует работоспособность ссылок.

---

## 🤝 Вклад

PR и Issues приветствуются! Если нашли рабочий канал-источник — добавляйте в `channels.txt`.

---

## 📄 Лицензия

MIT — используйте свободно.

---

<div align="center">

**⭐ Поставьте звезду, если проект оказался полезен!**

</div>