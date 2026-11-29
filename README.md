# Anton's Skills

Мои адаптации скиллов для Codex: разработка, дизайн и проверка результата.
Каждый скилл хранится отдельной папкой с `SKILL.md` и необходимыми файлами.

[![Validate skills](https://github.com/Anton3091/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/Anton3091/skills/actions/workflows/validate.yml)

## Каталог

| Раздел | Скилл | Для чего |
| --- | --- | --- |
| Дизайн | [design-system](skills/design/design-system) | Найти повторяющиеся элементы интерфейса, собрать или проверить общую дизайн-систему с учётом платформы. |
| Разработка | [feature-flagging](skills/development/feature-flagging) | Спланировать и проверить флаги функций, постепенный выпуск и откат. |
| Качество | [qa-testing](skills/quality/qa-testing) | Проверить реальные сценарии веб-интерфейса до или после выпуска; выбрать глубину проверки по риску. |
| Качество | [after-action-report](skills/quality/after-action-report) | Разобрать завершённый инцидент или проект: факты, причины, неизвестное и следующие действия. |

Это персональные адаптации четырёх скиллов [RampStack](https://github.com/rampstackco/claude-skills).
Исходные авторство и MIT-лицензии сохранены. Подробности — в [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
Стандартные скиллы Codex, плагины, установленные без переработки сторонние наборы
и отдельные скиллы Hermes в эту коллекцию не входят.

## Установка

Для команд ниже нужны Node.js и [CLI skills](https://github.com/vercel-labs/skills).
Сначала можно посмотреть доступные скиллы без установки:

```bash
npx skills add Anton3091/skills --list
```

Выбрать скиллы и установить глобально для Codex:

```bash
npx skills add Anton3091/skills -g -a codex
```

Установить один скилл:

```bash
npx skills add Anton3091/skills --skill qa-testing -g -a codex
```

Скиллы содержат ссылки на дополнительные навыки и инструменты. Их доступность
зависит от среды; установка этой коллекции сама по себе их не добавляет.

## Обновление установленных скиллов

Для копий, установленных через `skills`:

```bash
npx skills check
npx skills update
```

Последняя команда проверяет все скиллы, установленные через этот CLI.
Ручные копии без записи об источнике сначала нужно подключить к репозиторию через `skills add`.
Перед заменой собственных локальных изменений сохраните их в Git или отдельной копии.

## Обновление коллекции из локального Codex

```bash
git clone https://github.com/Anton3091/skills.git
cd skills
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt

# Только показать различия с локальной установкой.
.venv/bin/python scripts/manage.py sync

# Скопировать изменения из Codex в этот репозиторий.
.venv/bin/python scripts/manage.py sync --write
.venv/bin/python scripts/manage.py validate
.venv/bin/python -m unittest discover -s tests -v
git diff
git add skills catalog.json
git commit -m "Update personal skills"
git push
```

Источником по умолчанию служит папка `skills` внутри `CODEX_HOME`, а при отсутствии
этой переменной — `~/.codex/skills`. Другой источник задаётся через `--source-root`.
Команда читает локальные скиллы и меняет только файлы этой коллекции.
Самостоятельно создавать коммиты или публиковать изменения она не будет.

## Добавление скилла

1. Создайте `skills/<раздел>/<имя>/SKILL.md` с полями `name` и `description` в YAML-шапке.
2. Добавьте только необходимые ресурсы и лицензию. Для адаптации укажите исходник.
3. Добавьте запись в [catalog.json](catalog.json), перечислите разрешённые файлы и обновите таблицу выше.
4. Запустите проверку и просмотрите изменения перед публикацией.

Перенос из Codex ограничен списком файлов в каталоге. Новые файлы требуют отдельного
просмотра и добавления в этот список. Проверка блокирует символические ссылки,
известные форматы ключей и личные абсолютные пути; она дополняет ручной просмотр.

## Структура

```text
skills/
  design/design-system/
  development/feature-flagging/
  quality/after-action-report/
  quality/qa-testing/
catalog.json
scripts/manage.py
tests/
.github/workflows/validate.yml
```

Формат папок следует [Agent Skills](https://agentskills.io). Организация коллекции
опирается на примеры [Anthropic](https://github.com/anthropics/skills) и
[Vercel](https://github.com/vercel-labs/agent-skills).

## Лицензия

[MIT](LICENSE). Уведомления исходных авторов находятся рядом с соответствующими скиллами.
