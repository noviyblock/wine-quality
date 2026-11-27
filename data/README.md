# Данные Wine Quality

Источник: https://archive.ics.uci.edu/dataset/186/wine+quality (Cortez et al., 2009, DOI 10.24432/C56S3T). Лицензия CC BY 4.0. Используется только красное вино: 1599 строк.

Цель: quality — целочисленная оценка качества от 0 до 10.

Признаки: fixed acidity, volatile acidity, citric acid (кислотность); residual sugar (остаточный сахар); chlorides (хлориды); free sulfur dioxide и total sulfur dioxide (диоксид серы); density (плотность); pH; sulphates (сульфаты); alcohol (алкоголь).

raw/winequality-red.csv — исходная таблица с разделителем `;`. processed/wine.csv — таблица с разделителем `,`, теми же признаками и целью. processed/summary.json содержит параметры и число строк.

В data-v1 сохранены все строки, в data-v2 удалены полные дубликаты (1359 строк). Источник и задача не меняются. Подготовка управляется params.yaml. CSV и summary хранятся в DVC, этот документ — в Git.
