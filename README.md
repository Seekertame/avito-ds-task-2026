# Ранжирование объявлений Авито

Для воспроизведения достаточно [07_submission.ipynb](07_submission.ipynb). Он готовит признаки, обучает модели и упаковывает прогноз для Stepik.

Усредняю прогнозы трёх моделей CatBoostRanker с QuerySoftMax, по 330 деревьев в каждой. На валидации (день 4) получил NDCG@10 = 0,301466. Для Stepik обучил модели на всех пяти днях. Результат на тесте — **NDCG@10 = 0,29959649** по 10 466 выдачам с действиями.

## Данные

Скачайте три файла из [набора данных организаторов](https://disk.yandex.ru/d/j5Z5loitHyjUjg) и положите их рядом с `pack_submission.py`. Скрипт уже есть в репозитории. Файлы `.gz` оставьте сжатыми.

```text
DS Bootcamp Classic ML + LLM 27w1/
    train.csv.gz
    test.csv.gz
    sample_submission.csv
    pack_submission.py
```

## Запуск

Проверял на Windows с Python 3.13.15, без GPU. При первом запуске ноутбук скачает [RuBERT-tiny2 и токенизатор](https://huggingface.co/Vuy/rubert-tiny2-onnx/tree/b30bfc9ab0662a1996b61c89c97e04dd90904d9d) с Hugging Face (около 119 МБ).

Откройте терминал в корне репозитория и выполните команды для своей системы.

### Windows (PowerShell)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py
```

### Linux и macOS

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run.py
```

[run.py](run.py) выполнит ноутбук 07 и сохранит результаты в `07_submission.executed.ipynb`. Если работаете в Jupyter, вместо последней команды выберите ядро из `.venv` и запустите все ячейки ноутбука 07.

## Результат

В корне репозитория появятся два файла.

- `submission.csv` с прогнозами для всех 979 632 пар.
- `submission-top10.txt` с ответом для Stepik по 29 368 выдачам.

Ноутбук распаковывает ответ и сверяет все 287 393 позиции с сортировкой по прогнозу. При успешной проверке в последней ячейке будет `Расхождений в топ-10: 0`.

Повторный запуск использует модели из `models/submission_01`. Для переобучения задайте `RETRAIN = True` в первой кодовой ячейке. Если в папке уже есть другой ответ, скрипт остановится до перезаписи файлов.

## Эксперименты

[01. EDA](01_avito_eda.ipynb) · [02. Baseline](02_baseline.ipynb) · [03. Признаки](03_feature_engineering.ipynb) · [04. NLP](04_nlp.ipynb) · [05. Подбор параметров](05_model_optimization.ipynb) · [06. Ансамбли](06_ensemble.ipynb)
