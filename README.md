# SportStats CLI

CLI-приложение для сбора футбольной статистики (голы, угловые, желтые карточки).

## Установка
1. Клонируйте репозиторий.
2. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

## Настройка
1. Создайте файл `config.yaml` на основе `config.example.yaml`.
2. Установите переменные окружения для API ключей:
   ```bash
   export API_FOOTBALL_KEY="your_key_here"
   export FOOTBALL_DATA_KEY="your_key_here"
   ```
3. **Важно**: Перед использованием HTML-источников проверьте `robots.txt` и условия использования (Terms of Service) соответствующих сайтов.

## Запуск
- Сбор за сегодня:
  ```bash
  python main.py
  ```
- Сбор за конкретную дату:
  ```bash
  python main.py --date 2026-12-26
  ```
- Сбор по конкретному источнику (включая локальные):
  ```bash
  python main.py --date 2026-12-26 --source local-zenitbet
  ```
- Сбор без детальной статистики:
  ```bash
  python main.py --no-details
  ```
- Указание своего конфига и файла вывода:
  ```bash
  python main.py --config my_config.yaml --output results.csv -v
  ```

## Локальные источники (HTML)
Приложение поддерживает парсинг локальных HTML-файлов. Чтобы добавить данные:
1. Создайте папку для источника (например, `zenitbet/`).
2. Положите в неё HTML-файлы с именами в формате `YYYY-MM-DD.html`.
3. Настройте источник в `config.yaml` с типом `local`.

## Добавление нового источника
1. Создайте новый класс парсера в `parsers/`, унаследовав его от `BaseParser`.
2. Зарегистрируйте парсер в `parsers/registry.py`.
3. Добавьте описание источника в `config.yaml`.
