# Anton's Skills

Мой установленный набор дополнительных скиллов для Codex: **31 скилл**, включая
сторонние наборы и мои адаптации. Здесь сохранены локальные версии вместе
со справочниками, скриптами и ресурсами: 2 056 исходных файлов скиллов, около 47 МБ. К ним добавлены 56 файлов
с указанием источников и лицензиями, чтобы они сохранялись при установке отдельного скилла.

[![Validate skills](https://github.com/Anton3091/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/Anton3091/skills/actions/workflows/validate.yml)

## Каталог

| Раздел | Скилл | Назначение |
| --- | --- | --- |
| Анимация | [animate](skills/animation/animate) | Создание веб-анимаций |
| Анимация | [animate-expo](skills/animation/animate-expo) | Анимации React Native и Expo |
| Анимация | [animation-vocabulary](skills/animation/animation-vocabulary) | Названия анимационных эффектов |
| Анимация | [find-animation-opportunities](skills/animation/find-animation-opportunities) | Поиск мест для уместной анимации |
| Анимация | [improve-animations](skills/animation/improve-animations) | Аудит и план улучшения анимаций |
| Анимация | [review-animations](skills/animation/review-animations) | Ревью анимаций |
| Автоматизация | [autoglm-browser-agent](skills/automation/autoglm-browser-agent) | Управление браузером через AutoGLM |
| Cloudflare | [agents-sdk](skills/cloudflare/agents-sdk) | Агенты Cloudflare Workers |
| Cloudflare | [cloudflare](skills/cloudflare/cloudflare) | Платформа Cloudflare |
| Cloudflare | [cloudflare-email-service](skills/cloudflare/cloudflare-email-service) | Почта через Cloudflare |
| Cloudflare | [cloudflare-one](skills/cloudflare/cloudflare-one) | Cloudflare Zero Trust |
| Cloudflare | [cloudflare-one-migrations](skills/cloudflare/cloudflare-one-migrations) | Миграции на Cloudflare One |
| Cloudflare | [durable-objects](skills/cloudflare/durable-objects) | Состояние и координация в Durable Objects |
| Cloudflare | [sandbox-sdk](skills/cloudflare/sandbox-sdk) | Изолированное выполнение кода |
| Cloudflare | [turnstile-spin](skills/cloudflare/turnstile-spin) | Подключение Cloudflare Turnstile |
| Cloudflare | [web-perf](skills/cloudflare/web-perf) | Производительность веб-страниц |
| Cloudflare | [workers-best-practices](skills/cloudflare/workers-best-practices) | Разработка Cloudflare Workers |
| Cloudflare | [wrangler](skills/cloudflare/wrangler) | CLI Cloudflare Wrangler |
| Дизайн | [apple-design](skills/design/apple-design) | Принципы интерфейсов Apple |
| Дизайн | [design-system](skills/design/design-system) | Общая дизайн-система |
| Дизайн | [design-taste-frontend](skills/design/design-taste-frontend) | Веб-дизайн и реализация Taste Skill |
| Дизайн | [emil-design-eng](skills/design/emil-design-eng) | Проработка интерфейсов по подходу Эмиля Ковальски |
| Дизайн | [frontend-design](skills/design/frontend-design) | Визуальная концепция интерфейсов |
| Дизайн | [pick-ui-library](skills/design/pick-ui-library) | Выбор библиотеки интерфейса |
| Дизайн | [prototype](skills/design/prototype) | Сравнение вариантов интерфейса |
| Разработка | [ask-sonner](skills/development/ask-sonner) | Уведомления Sonner |
| Разработка | [feature-flagging](skills/development/feature-flagging) | Флаги функций и управляемый выпуск |
| Разработка | [write-swift](skills/development/write-swift) | Современный Swift |
| Планирование | [grill-me](skills/planning/grill-me) | Проверка планов через подробное интервью |
| Качество | [after-action-report](skills/quality/after-action-report) | Разбор итогов и инцидентов |
| Качество | [qa-testing](skills/quality/qa-testing) | Проверка веб-интерфейсов |

Имена в таблице совпадают с полями `name` в `SKILL.md`. Например, установленная
папка `taste-skill` содержит скилл с именем `design-taste-frontend`.

## Что входит

Коллекция собрана из двух локальных папок: `~/.codex/skills` и `~/.agents/skills`.
Авторство не ограничивает состав: сюда включены все дополнительные локально
установленные скиллы из этих папок, кроме `hatch-pet`, исключённого по моему решению.

Стандартная папка Codex `.system`, кеши плагинов, настройки аккаунтов, история
диалогов и скиллы отдельных профилей Hermes в этот снимок не входят.
Уже установленные локальные файлы при сборке коллекции не изменялись.

Это снимок используемых версий. Он сохраняет в том числе локальные изменения;
содержимое не заменялось последними версиями из исходных репозиториев.
Источники, лицензии и ограничения записаны в [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
и [catalog.json](catalog.json).

## Установка

Нужны Node.js и [CLI skills](https://github.com/vercel-labs/skills).
Посмотреть весь список без установки:

```bash
npx skills add Anton3091/skills --list
```

Выбрать скиллы и установить глобально для Codex:

```bash
npx skills add Anton3091/skills -g -a codex
```

Установить весь набор:

```bash
npx skills add Anton3091/skills --skill '*' -g -a codex
```

Установить один скилл:

```bash
npx skills add Anton3091/skills --skill design-taste-frontend -g -a codex
```

Скиллы могут требовать отдельные инструменты и плагины. Их установка сама по себе
эти зависимости не добавляет. AutoGLM содержит установленный исполняемый файл
для macOS на Apple Silicon. `grill-me` сохранён как установлен: он переадресует
запрос в `grilling`, которого в проверенных локальных папках нет.

## Обновление установленных копий

Для копий, установленных через `skills`:

```bash
npx skills check
npx skills update
```

Эти команды используют источник, записанный при установке. При установке из этого
репозитория обновления берутся из `Anton3091/skills`. Последняя команда проверяет
все скиллы, установленные через этот CLI. Ручные копии без записи об источнике
сначала нужно подключить через `skills add`. Перед заменой локальных изменений
сохраните их в Git или отдельной копии.

## Перенос изменений из локальной установки в GitHub

```bash
git clone https://github.com/Anton3091/skills.git
cd skills
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt

# Только показать различия.
.venv/bin/python scripts/manage.py sync

# Скопировать локальные изменения в этот репозиторий.
.venv/bin/python scripts/manage.py sync --write
.venv/bin/python scripts/manage.py validate
.venv/bin/python -m unittest discover -s tests -v
git diff
git add skills catalog.json
git commit -m "Update installed skills"
git push
```

Команда читает обе папки установки. Для источника Codex используется
`$CODEX_HOME/skills`, а без `CODEX_HOME` — `~/.codex/skills`. Общие скиллы читаются
из `~/.agents/skills`. Поле `sourceScope` в каталоге выбирает нужную папку,
`sourceFolder` сохраняет исходное имя установленного каталога.

Другие папки можно задать явно:

```bash
.venv/bin/python scripts/manage.py sync --source-root /path/to/codex/skills --agents-root /path/to/agents/skills
```

Перенос ограничен списком файлов в `catalog.json`. Новый файл требует просмотра
и добавления в каталог; неизвестные файлы блокируют запись. Исходные файлы перечислены в `files`,
добавленные сведения об источниках и лицензии — в `packageFiles`. Допустимые двоичные
ресурсы перечислены отдельно в `binaryFiles`. Настройки аккаунтов и ключи не копируются.
Команда не создаёт коммиты и не отправляет изменения самостоятельно.

## Добавление скилла

1. Создайте `skills/<раздел>/<имя>/SKILL.md` и перенесите необходимые ресурсы.
2. Добавьте запись в `catalog.json`: имя, раздел, источник установки и список файлов.
3. Сохраните исходную лицензию, укажите автора и источник в `THIRD_PARTY_NOTICES.md`.
4. Обновите таблицу выше, запустите проверку и просмотрите изменения.

В проверку входят структура каталога, YAML-шапки, состав файлов, наличие лицензий
или записанного статуса лицензирования, известные форматы ключей и личные пути
локального аккаунта. Проверка упаковки не заменяет выполнение каждого скилла на
реальной задаче.

Формат папок следует [Agent Skills](https://agentskills.io). Коллекция организована
по примеру [Anthropic](https://github.com/anthropics/skills) и
[Vercel](https://github.com/vercel-labs/agent-skills).

## Лицензии

Корневая [MIT-лицензия](LICENSE) относится к инструментам и документации этой
коллекции. Сторонние скиллы и ресурсы сохраняют свои лицензии и авторские права.
Полные тексты лицензий находятся в папках скиллов и в [licenses](licenses).
