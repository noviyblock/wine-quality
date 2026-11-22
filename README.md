# Wine Quality

Воспроизводимый baseline для предсказания оценки красного вина по 11 физико-химическим показателям. Модель — RandomForestRegressor, разделение train/test 80/20, seed 42. Цель проекта — повторяемый процесс загрузки и обучения.

## Данные

[Wine Quality, UCI](https://archive.ics.uci.edu/dataset/186/wine+quality), красное вино, 1599 наблюдений. Лицензия [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Cortez, P., Cerdeira, A., Almeida, F., Matos, T., & Reis, J. (2009). Wine Quality. DOI: 10.24432/C56S3T.
Токен не требуется. Скрипт скачивает архив, проверяет число строк, столбцов и отсутствие пропусков, затем сохраняет CSV в data/raw/.

## Запуск

Нужны Git, uv и Python 3.12 (uv может установить Python автоматически).
Выполнять из корня проекта:

```bash
uv sync --locked
uv run pre-commit install
uv run python -m src.get_data
uv run ruff check .
uv run ruff format --check .
uv run pre-commit run --all-files
uv run python -m src.train
```

При первом клонировании все файлы уже отслеживаются Git. В новом репозитории перед pre-commit выполните `git add .`.

Результаты: artifacts/model.pkl и artifacts/metrics.json. Метрики MAE, RMSE и R² рассчитаны на отложенной выборке. JSON также содержит время запуска и SHA-256 данных и модели. Каждый запуск перезаписывает оба результата. Время меняется, метрики при одинаковом окружении и данных воспроизводятся. Pickle следует загружать только из доверенного источника.

Данные, модель, виртуальное окружение и .env исключены из Git. Для следующих домашних работ используется этот же датасет.

## Проверка настроек Ruff

```bash
printf 'import os\n' > src/lint_probe.py
uv run ruff check src/lint_probe.py
uv run pre-commit run --files src/lint_probe.py
python -c "from pathlib import Path; Path('src/lint_probe.py').unlink()"
```

На временном файле ожидается ошибка F401; после его удаления обычные проверки должны проходить.
