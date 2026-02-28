# Config Migrator

CLI-инструмент на Go, который мигрирует старый YAML-конфиг в новую
версию: переименовывает поля (`address` → `host`), добавляет дефолтный
`log_level` на основе `debug` и сохраняет результат в новый файл.

Проект создан для демонстрации работы с Go + YAML + black-box
тестированием на Python/pytest.

[![CI](https://github.com/yar4e4/cfg-migrator/actions/workflows/ci.yml/badge.svg)](https://github.com/yar4e4/cfg-migrator/actions/workflows/ci.yml)

------------------------------------------------------------------------

## Возможности

-   Читает старый конфиг (поля: `version`, `address`, `port`, `debug`)
-   Создаёт новый конфиг:
    -   `version` → всегда `"2.0"`
    -   `address` → `host`
    -   `port` остаётся как есть
    -   `debug: true` → `log_level: "debug"`
    -   `debug: false` (или отсутствует) → `log_level: "info"`
-   Сохраняет результат в указанный файл
-   Выводит понятные сообщения и exit-коды

------------------------------------------------------------------------

## Требования

-   Go 1.22+
-   Python 3.8+ (с `pytest` и `pyyaml`)

------------------------------------------------------------------------

## Установка

``` bash
git clone https://github.com/yar4e4/cfg-migrator.git
cd cfg-migrator
go mod tidy
```

------------------------------------------------------------------------

## Настройка окружения (один раз)

``` bash
make setup
```

------------------------------------------------------------------------

## Сборка и тесты

``` bash
make test
```

Или по шагам:

``` bash
make build
make test
```

------------------------------------------------------------------------

## Использование

``` bash
make build
bin/migrator старый.yaml новый.yaml
```

Пример:

``` bash
bin/migrator tests/data/old_v1.yaml tests/data/new.yaml
```

Вывод при успехе:

    Migration completed. New config saved to: tests/data/new.yaml

------------------------------------------------------------------------

## Примеры конфигов

### Исходный

``` yaml
version: "1.0"
address: api.example.com
port: 8080
debug: true
```

### После миграции

``` yaml
version: "2.0"
host: api.example.com
port: 8080
log_level: debug
```

------------------------------------------------------------------------

## Тестирование

Тесты black-box проверяют:

-   код возврата
-   вывод в консоль
-   содержимое созданного файла

``` bash
make test
```

------------------------------------------------------------------------

## Структура проекта

    ├── main.go
    ├── go.mod
    ├── go.sum
    ├── Makefile
    ├── pytest.ini
    ├── .gitignore
    ├── README.md
    ├── tests/
    │   ├── conftest.py
    │   ├── test_migrator.py
    │   └── data/              # тестовые YAML-файлы
    └── bin/                   # собранный бинарник (после запуска)
