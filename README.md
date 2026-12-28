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
  python main.py --date 2024-05-20
  ```
- Сбор без детальной статистики (пропуск дополнительных запросов к API):
  ```bash
  python main.py --no-details
  ```
- Указание своего конфига и файла вывода:
  ```bash
  python main.py --config my_config.yaml --output results.csv -v
  ```

## Добавление нового источника
1. Создайте новый класс парсера в `parsers/`, унаследовав его от `BaseParser`.
2. Зарегистрируйте парсер в `parsers/registry.py`.
3. Добавьте описание источника в `config.yaml`.
