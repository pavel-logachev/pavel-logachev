<a href="https://logachev.net/"><picture><source media="(max-width: 767px)" srcset="assets/profile-banner-mobile.png"><img src="assets/profile-banner.png" alt="Павел Логачев. ИИ-агенты для продаж и закупок. Мой агент для поиска клиентов в госзакупках работает в боевом режиме, код открыт. 20 лет в ИТ, веду проекты системной интеграции до 250 млн ₽. Код открыт, тесты и CI, решения за человеком. Макет карточки лида в Telegram на синтетических данных, DSH Mobile на телефоне, оверлей Voice Input «Слушаю»."></picture></a>

[Сайт](https://logachev.net/) · [Все проекты](https://logachev.net/projects/) · [Написать в Telegram](https://t.me/pavel_logachev)

Внедряю ИИ-агентов в бизнес. Агент забирает рутину у сотрудников: находит целевые тендеры, готовит КП, отвечает клиентам. Людям остается работа, которая приносит деньги. В ИТ 20 лет: десять лет был инженером, последние десять и сейчас веду проекты системной интеграции для госсектора и крупных компаний до 250 млн ₽.

Свои ИИ-проекты делаю с командой ИИ-агентов. Код пишут агенты, я проектирую, проверяю и запускаю. Здесь их открытый код, релизы и ограничения.

## Главные проекты

<a href="https://github.com/pavel-logachev/ai-tender-radar"><picture><source media="(max-width: 767px)" srcset="assets/card-ai-tender-radar-mobile.png"><img src="assets/card-ai-tender-radar.png" alt="AI Tender Radar, ИИ-агент, работает: макет карточки лида в Telegram на синтетических данных - закупка, срок, заказчик, контакт и начало разговора."></picture></a>

**[AI Tender Radar](https://github.com/pavel-logachev/ai-tender-radar) – кому звонить, из открытых закупок.** Агент читает закупки серверов и СХД на Bidzaar, документы и отчетность ФНС, находит контакт с телефоном (бывает, что это номер отдела или приемной) и присылает менеджеру в Telegram карточку для звонка. Цифры телефона код сверяет с прочитанным источником. Работает в боевом режиме, разобрал закупки сотен компаний. 726 тестов.

[![Проверки в CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/ai-tender-radar/quality.yml?branch=main&style=flat-square&label=CI&labelColor=0b0f14)](https://github.com/pavel-logachev/ai-tender-radar/actions/workflows/quality.yml) [![Лицензия](https://img.shields.io/github/license/pavel-logachev/ai-tender-radar?style=flat-square&label=%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F&labelColor=0b0f14&color=7f99ad)](https://github.com/pavel-logachev/ai-tender-radar/blob/main/LICENSE)

**Что посмотреть:** [сверка контактов с источником](https://github.com/pavel-logachev/ai-tender-radar/blob/main/agent_radar/lead_agent/grounding.py) · [архитектура](https://github.com/pavel-logachev/ai-tender-radar/blob/main/docs/ARCHITECTURE.md) · [протокол проверки](https://github.com/pavel-logachev/ai-tender-radar/blob/main/docs/VERIFICATION.md) · [что опубликовано](https://github.com/pavel-logachev/ai-tender-radar/blob/main/docs/PUBLICATION_BOUNDARY.md) · [разбор в журнале](https://logachev.net/journal/ii-agent-dlya-generacii-lidov-zakupki/) · [демо на 1 минуту](https://logachev.net/ai/tendery/#demo)

<a href="https://github.com/pavel-logachev/dsh-mobile"><picture><source media="(max-width: 767px)" srcset="assets/card-dsh-mobile-mobile.png"><img src="assets/card-dsh-mobile.png" alt="DSH Mobile, приложение для Android, выпущено: список чатов, чат с работающим агентом и выбор проекта."></picture></a>

**[DSH Mobile](https://github.com/pavel-logachev/dsh-mobile) – управление ИИ-агентами с телефона.** Неофициальный Android-клиент для DeepSeek Harness: чат проекта, задача агенту, ответ в реальном времени и уведомление, когда агент закончил. Приложение, плагин для компьютера и защищенное соединение по Wi-Fi или через Tailscale, без облака. 551 модульный тест у приложения, 389 у плагина.

[![Последний релиз](https://img.shields.io/github/v/release/pavel-logachev/dsh-mobile?style=flat-square&label=%D1%80%D0%B5%D0%BB%D0%B8%D0%B7&labelColor=0b0f14&color=c3f451)](https://github.com/pavel-logachev/dsh-mobile/releases/latest) [![Проверки в CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/dsh-mobile/ci.yml?branch=main&style=flat-square&label=CI&labelColor=0b0f14)](https://github.com/pavel-logachev/dsh-mobile/actions/workflows/ci.yml) [![Лицензия](https://img.shields.io/github/license/pavel-logachev/dsh-mobile?style=flat-square&label=%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F&labelColor=0b0f14&color=7f99ad)](https://github.com/pavel-logachev/dsh-mobile/blob/main/LICENSE)

**Что посмотреть:** [архитектура](https://github.com/pavel-logachev/dsh-mobile/blob/main/docs/ARCHITECTURE.md) · [протокол](https://github.com/pavel-logachev/dsh-mobile/blob/main/docs/PROTOCOL.md) · [безопасность](https://github.com/pavel-logachev/dsh-mobile/blob/main/docs/SECURITY.md) · [технический разбор на Хабре](https://habr.com/ru/articles/1099110/) · [скачать APK](https://github.com/pavel-logachev/dsh-mobile/releases/latest)

<a href="https://github.com/pavel-logachev/voice-input"><picture><source media="(max-width: 767px)" srcset="assets/card-voice-input-mobile.png"><img src="assets/card-voice-input.png" alt="Voice Input, приложение для Windows, выпущено: оверлей диктовки в трех состояниях - «Слушаю», «Распознаю», «Готово»."></picture></a>

**[Voice Input](https://github.com/pavel-logachev/voice-input) – голосовой ввод в поля Windows.** Зажали клавишу, сказали фразу, отпустили, и текст появился у курсора. Распознавание через OpenAI по ключу пользователя, на компьютере без интернета (модели GigaAM от Сбера или tinyasr от Telegram) или на своем сервере. 258 автотестов. GigaAM понимает только русскую речь, tinyasr – еще английскую и украинскую.

[![Последний релиз](https://img.shields.io/github/v/release/pavel-logachev/voice-input?style=flat-square&label=%D1%80%D0%B5%D0%BB%D0%B8%D0%B7&labelColor=0b0f14&color=c3f451)](https://github.com/pavel-logachev/voice-input/releases/latest) [![Проверки в CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/voice-input/ci.yml?branch=main&style=flat-square&label=CI&labelColor=0b0f14)](https://github.com/pavel-logachev/voice-input/actions/workflows/ci.yml) [![Лицензия](https://img.shields.io/github/license/pavel-logachev/voice-input?style=flat-square&label=%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F&labelColor=0b0f14&color=7f99ad)](https://github.com/pavel-logachev/voice-input/blob/main/LICENSE)

**Что посмотреть:** [архитектура](https://github.com/pavel-logachev/voice-input/blob/main/docs/ARCHITECTURE.md) · [тесты](https://github.com/pavel-logachev/voice-input/tree/main/tests) · [исследование локальных моделей](https://github.com/pavel-logachev/voice-input/blob/main/docs/MODEL_RESEARCH.md) · [скачать установщик](https://github.com/pavel-logachev/voice-input/releases/latest)

## Как я проверяю код, который пишут агенты

- У каждого проекта автотесты и CI. 726 тестов в Tender Radar, 551 в DSH Mobile, 258 в Voice Input.
- Факты, цифры и деньги проверяет код, а не модель. Телефон в карточке Tender Radar сверяется с источником, цены и остатки в Stock Configurator подставляет код.
- Решения с последствиями принимает человек: звонок, отправку КП, состав спецификации.
- Ограничения и то, что не опубликовано, описаны в README каждого проекта.

## Другие проекты

- **[Stock Configurator](https://github.com/pavel-logachev/stock-configurator)** – черновик серверной спецификации в Excel из наличия на складе дистрибьютора. Цены и остатки подставляет код, состав подтверждает инженер. Первая рабочая версия.
- **[«Пора»](https://github.com/pavel-logachev/pora)** – напоминания о лекарствах на Android, напоминания и справочник ЕСКЛП на 23 001 препарат работают без аккаунта и интернета. 78 автотестов.
- **[AI Proposal Builder](https://logachev.net/journal/kommercheskoe-predlozhenie-ii/)** – КП по шаблону компании в DOCX и PDF, суммы и НДС считает программа. Первая рабочая версия.
- **[Портал заявок на поддержку предприятий](https://logachev.net/projects/#case-fund-portal)** – реестр заявок, этапы, роли и генерация документов. Пилот и прототип, код закрыт.
- **[«Реснички от Юли»](https://resnichki.moscow/)** – сайт студии и реклама, заявки сразу в Telegram. Клиентский проект, код закрыт.

## Работа со мной

Делаю ИИ-агентов и автоматизацию (внедрение от 50 000 ₽ за 2–4 недели, сопровождение от 9 900 ₽ в месяц), а также сайты, Telegram-ботов, веб-сервисы и приложения. Цены и сроки на [logachev.net](https://logachev.net/). Разбор задачи на 20–30 минут бесплатный, цену называю до начала работы, 30 дней исправлений после запуска.

Написать: [Telegram](https://t.me/pavel_logachev) · [pavel@logachev.net](mailto:pavel@logachev.net). Работаю из Москвы, удаленно по России и СНГ.

В ноябре 2026 года прошел онлайн-курс Хельсинкского университета «Elements of AI» ([сертификат](https://certificates.mooc.fi/validate/5bdkbulf8vh)) и три курса Гарвардского университета: CS50P по программированию на Python ([сертификат](https://cs50.harvard.edu/certificates/0d190f08-a16f-459b-a193-17d1925ad103)), CS50AI по искусственному интеллекту ([сертификат](https://cs50.harvard.edu/certificates/d9e58d37-88c4-44ed-8af4-91d687e829b3)) и CS50 SQL по базам данных ([сертификат](https://cs50.harvard.edu/certificates/52838d96-925d-4ce2-8ff1-4610fe8f51a1)).
