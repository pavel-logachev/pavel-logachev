<a href="https://logachev.net/"><picture><source media="(max-width: 767px)" srcset="assets/profile-banner-mobile.png"><img src="assets/profile-banner.png" alt="Павел Логачев – архитектор ИИ-систем и цифровых продуктов: ИИ-агенты, сайты, боты TG и MAX, веб-сервисы и приложения · logachev.net"></picture></a>

[logachev.net](https://logachev.net/) · [Мой AI-сетап и MCP](https://logachev.net/setup/) · [Все 21 проект и демо](https://logachev.net/projects/) · [Статьи на Хабре](https://habr.com/ru/users/pavel-logachev/) · [LinkedIn](https://www.linkedin.com/in/pavel-logachev/) · [Telegram](https://t.me/pavel_logachev) · [English version](README.md)

Архитектор ИИ-систем и цифровых продуктов. Проектирую и запускаю ИИ-агентов, сайты, ботов и Mini Apps для Telegram и MAX, веб-сервисы и приложения для Android, iOS и Windows – полный цикл от архитектуры до продакшена. В ИТ 20 лет: первые десять лет руками в инфраструктуре и ИБ, следующие десять – в крупных B2B-продажах и закупках по 44-ФЗ и 223-ФЗ.

Работаю в собственном мультиагентном контуре разработки с разделением ролей моделей, общей памятью, живой браузерной приемкой и тысячами автопроверок – подробная архитектура и публичный read-only MCP-сервер профиля (`https://logachev.net/mcp`) открыты на **[logachev.net/setup/](https://logachev.net/setup/)**. Здесь открытые репозитории, релизы, CI и честные границы каждого решения.

## Ключевые проекты

<a href="https://github.com/pavel-logachev/ai-tender-radar"><picture><source media="(max-width: 767px)" srcset="assets/card-ai-tender-radar-mobile.png"><img src="assets/card-ai-tender-radar.png" alt="AI Tender Radar – отбор закупок и проверенные B2B-лиды. ИИ-агент в работе, 726 тестов, AGPL-3.0."></picture></a>

**[AI Tender Radar](https://github.com/pavel-logachev/ai-tender-radar) – кому звонить по открытым закупкам.** Агент читает закупки серверов и СХД на Bidzaar, документы и отчетность ФНС, сверяет цифры телефона кодом с прочитанным источником и присылает менеджеру в Telegram карточку для звонка. Работает в боевом режиме, разобрал закупки сотен компаний, 726 автотестов.

[![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/ai-tender-radar/quality.yml?branch=main&style=flat-square&label=CI&labelColor=0b0f14)](https://github.com/pavel-logachev/ai-tender-radar/actions/workflows/quality.yml) [![Лицензия](https://img.shields.io/github/license/pavel-logachev/ai-tender-radar?style=flat-square&label=%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F&labelColor=0b0f14&color=7f99ad)](https://github.com/pavel-logachev/ai-tender-radar/blob/main/LICENSE)

**Посмотреть:** [сверка контактов в коде](https://github.com/pavel-logachev/ai-tender-radar/blob/main/agent_radar/lead_agent/grounding.py) · [архитектура](https://github.com/pavel-logachev/ai-tender-radar/blob/main/docs/ARCHITECTURE.md) · [протокол проверки](https://github.com/pavel-logachev/ai-tender-radar/blob/main/docs/VERIFICATION.md) · [разбор в журнале](https://logachev.net/journal/ii-agent-dlya-generacii-lidov-zakupki/) · [демо на 1 минуту](https://logachev.net/ai/tendery/#demo)

---

<a href="https://github.com/pavel-logachev/dsh-mobile"><picture><source media="(max-width: 767px)" srcset="assets/card-dsh-mobile-mobile.png"><img src="assets/card-dsh-mobile.png" alt="DSH Mobile 1.1.0 – управление ИИ-агентами на ПК с Android, офлайн-диктовкой tinyasr, выбором модели и статистикой чата. Kotlin, Compose, 1 030 тестов, GPL-3.0."></picture></a>

**[DSH Mobile](https://github.com/pavel-logachev/dsh-mobile) – управление ИИ-агентами с телефона (`v1.1.0`, опубликовано в [RuStore](https://www.rustore.ru/catalog/app/dev.dshmobile.app)).** Неофициальный Android-клиент и плагин для DeepSeek Harness (`0.2.0`–`0.4.0`): подключение по QR через Wi-Fi или Tailscale без облака, встроенная офлайн-диктовка `tinyasr` (`en-ru-uk`), выбор модели и усилий рассуждения для нового чата, статистика чата с индикатором пиковых часов DeepSeek, подсветка кода и diff, кликабельные ссылки, интерактивные вопросы агента, закрепление проектов, фото, файлы, уведомления и встроенный демо-режим. 612 тестов в приложении, 399 в плагине и 19 в relay. GNU GPL-3.0.

[![Релиз](https://img.shields.io/github/v/release/pavel-logachev/dsh-mobile?style=flat-square&label=%D1%80%D0%B5%D0%BB%D0%B8%D0%B7&labelColor=0b0f14&color=00E599)](https://github.com/pavel-logachev/dsh-mobile/releases/latest) [![RuStore](https://img.shields.io/badge/RuStore-%D1%81%D0%BA%D0%B0%D1%87%D0%B0%D1%82%D1%8C-0077ff?style=flat-square&labelColor=0b0f14)](https://www.rustore.ru/catalog/app/dev.dshmobile.app) [![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/dsh-mobile/ci.yml?branch=main&style=flat-square&label=CI&labelColor=0b0f14)](https://github.com/pavel-logachev/dsh-mobile/actions/workflows/ci.yml) [![Звезды](https://img.shields.io/github/stars/pavel-logachev/dsh-mobile?style=flat-square&label=stars&labelColor=0b0f14&color=5ee7ff)](https://github.com/pavel-logachev/dsh-mobile/stargazers) [![Лицензия](https://img.shields.io/github/license/pavel-logachev/dsh-mobile?style=flat-square&label=%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F&labelColor=0b0f14&color=7f99ad)](https://github.com/pavel-logachev/dsh-mobile/blob/main/LICENSE)

**Посмотреть:** [скачать в RuStore](https://www.rustore.ru/catalog/app/dev.dshmobile.app) · [архитектура](https://github.com/pavel-logachev/dsh-mobile/blob/main/docs/ARCHITECTURE.md) · [протокол](https://github.com/pavel-logachev/dsh-mobile/blob/main/docs/PROTOCOL.md) · [безопасность](https://github.com/pavel-logachev/dsh-mobile/blob/main/docs/SECURITY.md) · [разбор на Хабре](https://habr.com/ru/articles/1099110/) · [скачать APK](https://github.com/pavel-logachev/dsh-mobile/releases/latest)

---

<a href="https://github.com/pavel-logachev/bron"><picture><source media="(max-width: 767px)" srcset="assets/card-bron-mobile.png"><img src="assets/card-bron.png" alt="Бронь – ИИ-запись на услуги с предоплатой ЮKassa и MCP-сервером. 331 тест, MIT."></picture></a>

**[Бронь](https://github.com/pavel-logachev/bron) – запись на услуги с предоплатой ЮKassa и MCP-сервером.** Собрано на хакатоне ЮKassa MCP (декабрь 2026). Чат-администратор подбирает услугу и окно, держит бронь 15 минут, подтверждает запись только по реальному статусу оплаты ЮKassa с чеком 54-ФЗ и открывает MCP-сервер из 10 инструментов для сторонних ИИ-помощников покупателей. 331 тест и 0 нарушений инвариантов на 102 проверочных сценариях.

[![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/bron/ci.yml?branch=main&style=flat-square&label=CI&labelColor=0b0f14)](https://github.com/pavel-logachev/bron/actions/workflows/ci.yml) [![Лицензия](https://img.shields.io/github/license/pavel-logachev/bron?style=flat-square&label=%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F&labelColor=0b0f14&color=7f99ad)](https://github.com/pavel-logachev/bron/blob/main/LICENSE)

**Посмотреть:** [живой стенд](https://bron.hack.logachev.net) · [спецификация](https://github.com/pavel-logachev/bron/blob/main/docs/SPEC.md) · [архитектура](https://github.com/pavel-logachev/bron/blob/main/docs/ARCHITECTURE.md) · [отчет по эвалам](https://github.com/pavel-logachev/bron/blob/main/eval/REPORT.md) · [кейс на сайте](https://logachev.net/projects/#case-bron)

---

<a href="https://github.com/pavel-logachev/digital-mechanic"><picture><source media="(max-width: 767px)" srcset="assets/card-digital-mechanic-mobile.png"><img src="assets/card-digital-mechanic.png" alt="Цифровой механик – диагностика ДВС со ссылками на страницы PDF-руководств. 68 тестов, MIT."></picture></a>

**[Цифровой механик](https://github.com/pavel-logachev/digital-mechanic) – ИИ-помощник для механика автопарка.** Хакатон Softline «ИИкузница» (ноябрь 2026). Переводит вердикт акустической ML-диагностики двигателя в понятный план проверки, отвечает голосом и текстом строго по PDF-руководству модели со ссылкой на конкретную страницу и собирает черновик заявки в ТОиР с отправкой только по кнопке механика. 68 автотестов.

[![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/digital-mechanic/tests.yml?branch=main&style=flat-square&label=CI&labelColor=0b0f14)](https://github.com/pavel-logachev/digital-mechanic/actions/workflows/tests.yml) [![Лицензия](https://img.shields.io/github/license/pavel-logachev/digital-mechanic?style=flat-square&label=%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F&labelColor=0b0f14&color=7f99ad)](https://github.com/pavel-logachev/digital-mechanic/blob/main/LICENSE)

**Посмотреть:** [исходный код](https://github.com/pavel-logachev/digital-mechanic) · [кейс на сайте](https://logachev.net/projects/#case-digital-mechanic)

---

<a href="https://github.com/pavel-logachev/voice-input"><picture><source media="(max-width: 767px)" srcset="assets/card-voice-input-mobile.png"><img src="assets/card-voice-input.png" alt="Voice Input 1.6.0 – голосовой ввод по горячей клавише и Win + H в Windows с Gemini дословно, OpenAI и офлайн STT. .NET 10, 382 теста, MIT."></picture></a>

**[Voice Input](https://github.com/pavel-logachev/voice-input) – голосовой ввод в поля Windows (`v1.6.0`).** Зажали `Ctrl + Shift + Space` или нажали клавишу диктовки (`Win + H`) / `Ctrl + Shift + K`, продиктовали фразу – текст появился у курсора. Перехватывает стандартный `Win + H` вместо диктовки Windows, показывает компактную капсулу записи с плавной анимацией уровня и пульса. Пять движков распознавания: Google Gemini (`gemini-transcribe-1`, строго дословный режим с пунктуацией без пересказа), OpenAI, локально без интернета (GigaAM от Сбера или tinyasr от Telegram) и собственный сервер. 382 автотеста.

[![Релиз](https://img.shields.io/github/v/release/pavel-logachev/voice-input?style=flat-square&label=%D1%80%D0%B5%D0%BB%D0%B8%D0%B7&labelColor=0b0f14&color=00E599)](https://github.com/pavel-logachev/voice-input/releases/latest) [![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/voice-input/ci.yml?branch=main&style=flat-square&label=CI&labelColor=0b0f14)](https://github.com/pavel-logachev/voice-input/actions/workflows/ci.yml) [![Лицензия](https://img.shields.io/github/license/pavel-logachev/voice-input?style=flat-square&label=%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F&labelColor=0b0f14&color=7f99ad)](https://github.com/pavel-logachev/voice-input/blob/main/LICENSE)

**Посмотреть:** [архитектура](https://github.com/pavel-logachev/voice-input/blob/main/docs/ARCHITECTURE.md) · [тесты](https://github.com/pavel-logachev/voice-input/tree/main/tests) · [сравнение локальных моделей](https://github.com/pavel-logachev/voice-input/blob/main/docs/MODEL_RESEARCH.md) · [скачать установщик](https://github.com/pavel-logachev/voice-input/releases/latest)

---

<a href="https://github.com/pavel-logachev/pora"><picture><source media="(max-width: 767px)" srcset="assets/card-pora-mobile.png"><img src="assets/card-pora.png" alt="Пора 2.1 – напоминания о приеме лекарств, нативный виджет и учет аптечки на Android, без аккаунта и интернета. Опубликовано в RuStore. 286 тестов, MIT."></picture></a>

**[«Пора»](https://github.com/pavel-logachev/pora) – напоминания о приеме лекарств и учет аптечки на Android (`v2.1.0`, опубликовано в [RuStore](https://www.rustore.ru/catalog/app/net.logachev.pora)).** Автономная сборка для RuStore работает полностью локально на телефоне – без аккаунта, рекламы, сетевых запросов и системного облачного бэкапа Android. Монохромный интерфейс в OLED-темной и теплой светлой темах, нативный виджет «Ближайший прием» на главный экран с отметкой «Принял» в одно касание и отменой, адаптивная иконка, упрощенный экран добавления лекарства, гибкие графики, точные будильники Android с экраном диагностики надежности, 12-сегментная шкала остатков с прогнозом в днях, календарь истории со сводкой для врача и экспортом CSV, а также офлайн-справочник ЕСКЛП Минздрава РФ на 23 366 препаратов (обновлен 09.12.2026). 242 теста приложения, 44 нативных Android-теста, 8 тестов бэкенда, Expo Doctor 21/21.

[![RuStore](https://img.shields.io/badge/RuStore-%D0%BE%D0%BF%D1%83%D0%B1%D0%BB%D0%B8%D0%BA%D0%BE%D0%B2%D0%B0%D0%BD%D0%BE-0077FF?style=flat-square&labelColor=0b0f14)](https://www.rustore.ru/catalog/app/net.logachev.pora) [![Релиз](https://img.shields.io/github/v/release/pavel-logachev/pora?style=flat-square&label=%D1%80%D0%B5%D0%BB%D0%B8%D0%B7&labelColor=0b0f14&color=2dd4a8)](https://github.com/pavel-logachev/pora/releases/latest) [![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/pora/ci.yml?branch=main&style=flat-square&label=CI&labelColor=0b0f14)](https://github.com/pavel-logachev/pora/actions) [![Лицензия](https://img.shields.io/github/license/pavel-logachev/pora?style=flat-square&label=%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F&labelColor=0b0f14&color=7f99ad)](https://github.com/pavel-logachev/pora/blob/main/LICENSE)

**Посмотреть:** [RuStore](https://www.rustore.ru/catalog/app/net.logachev.pora) · [релиз 2.1.0](https://github.com/pavel-logachev/pora/blob/main/docs/release/RELEASE_NOTES_2.1.0.md) · [архитектура](https://github.com/pavel-logachev/pora/blob/main/docs/ARCHITECTURE.md) · [кейс на сайте](https://logachev.net/projects/#case-pora) · [скачать APK](https://github.com/pavel-logachev/pora/releases/latest)

## Инженерные принципы

- **Цифры, деньги и факты держит детерминированный код.** Телефон в Tender Radar сверяется с прочитанным текстом, цены и остатки в Stock Configurator и «Брони» берутся из кода и API без догадок модели.
- **LLM работает с текстом и черновиками.** Разбор неструктурированных ТЗ, свободные запросы клиентов, поиск по PDF-руководствам и подготовка черновиков.
- **Решения с последствиями принимает человек.** Звонок, отправка КП, возврат предоплаты или заявка на ремонт уходят только после явного подтверждения сотрудника.
- **2 400+ автотестов и CI.** У ключевых репозиториев есть тесты, проверки качества и четкое описание границ системы в README.

## Остальные проекты

| Проект | Что делает | Стек и статус |
| --- | --- | --- |
| **[AI-Native CRM](https://logachev.net/journal/ai-native-crm-s-agentami/)** | Командный центр для B2B на 15 MCP-инструментов: экран «Пульс», очередь согласования писем человеком, шифрование AES-256-GCM, режим показа Shift+P и живое демо в браузере | FastAPI · PostgreSQL 16 · React 19 · код закрыт |
| **[Agent Approval Gate](https://github.com/pavel-logachev/agent-approval-gate)** | Отдельный 67-строчный модуль согласования черновиков ИИ-агента с проверкой SHA-256 и защитой от подмены (11 тестов) | Python · FastAPI · MIT |
| **[5 интерактивных 3D-концептов для B2B](https://logachev.net/projects/)** | Вымышленные сайты производств с легким 3D (19–32 КБ кода) и калькуляторами: газовая турбина, палитра RAL, нагрузка на оси трала, плиточная заморозка, 3D-европаллета | Three.js · WebGL · живые демо |
| **[Stock Configurator](https://github.com/pavel-logachev/stock-configurator)** | Черновик серверной спецификации в Excel из наличия склада дистрибьютора; артикулы и суммы проверяет код, состав подтверждает инженер | Python · FastAPI · PostgreSQL · AGPL-3.0 |
| **[AI Proposal Builder](https://logachev.net/journal/kommercheskoe-predlozhenie-ii/)** | КП по шаблону компании в DOCX и PDF, суммы и НДС считает программа | Рабочая сборка · код закрыт |
| **[Портал заявок на поддержку](https://logachev.net/projects/#case-fund-portal)** | Два личных кабинета, этапы согласования, роли и генерация документов | Пилот и прототип · код закрыт |
| **[«Реснички от Юли»](https://logachev.net/cases/resnichki/)** | Запуск школы с нуля: сайт на 26 страниц, поиск, карты, Директ и мгновенные заявки в Telegram | Живой кейс · код закрыт |
| **[DevOps (Yandex Cloud)](https://github.com/pavel-logachev/netology-devops-diploma)** | Отказоустойчивый веб-стек: Terraform, Ansible, ALB, Prometheus, Grafana, ELK и [практические работы](https://github.com/pavel-logachev/netology-homeworks) | HCL · Ansible · Docker · SQL |

## Сотрудничество и сертификаты

Разрабатываю и запускаю продукты под ключ по договору ИП (ИИ-агенты, сайты, боты и Mini Apps для Telegram и MAX, веб-сервисы и приложения), выстраиваю AI-контуры для команд, а также открыт к архитектурному консалтингу и ролям AI Architect / Head of AI. Цены, 21 проект и демо, архитектура AI-сетапа и публичный MCP – на **[logachev.net](https://logachev.net/)**.

- **Публичный MCP (read-only):** `https://logachev.net/mcp` · [Архитектура и JSON-конфиг](https://logachev.net/setup/#mcp)
- **Связаться:** [Telegram](https://t.me/pavel_logachev) · [pavel@logachev.net](mailto:pavel@logachev.net) · [Хабр](https://habr.com/ru/users/pavel-logachev/) · [LinkedIn](https://www.linkedin.com/in/pavel-logachev/) · Москва, удаленно по России и СНГ
- **Сертификаты (ноябрь 2026):** Гарвард [CS50P](https://cs50.harvard.edu/certificates/0d190f08-a16f-459b-a193-17d1925ad103) (Python) · [CS50AI](https://cs50.harvard.edu/certificates/d9e58d37-88c4-44ed-8af4-91d687e829b3) (ИИ) · [CS50 SQL](https://cs50.harvard.edu/certificates/52838d96-925d-4ce2-8ff1-4610fe8f51a1) (базы данных) · Хельсинкский университет [Elements of AI](https://certificates.mooc.fi/validate/5bdkbulf8vh)
