# Gemini Omni 1.2 Flash — роли изображений и видео

Сверено 14 декабря 2026 с [инструкцией Google по режимам](https://ai.google.dev/gemini-api/docs/omni#tasks-parameter) и [лимитами медиа](https://ai.google.dev/gemini-api/docs/omni#limitations).

## 1. Миграция материалов

Google пометил старые управляющие теги как устаревшие. Для прямого Gemini API убери из копии прежнего промпта `<FIRST_FRAME>`, `<LAST_FRAME>`, `<IMAGE_REF_N>`, `<VIDEO_REF_N>`, блоки `[# Sources ...]`, `[# References ...]` и технические ссылки вида `@Image1`. Перенеси их смысл в обычные предложения. Исходную версию проекта сохрани для сверки.

1. До сборки запроса выпиши в порядке загрузки имена, версии и роль каждого файла. Отдельно пометь, какие свойства использовать запрещено.
2. Сохрани тот же порядок в массиве `input`. Опиши назначение словами через `the first image`, `the second image`, `the reference video`. При смешанных типах добавь короткий визуальный признак.
3. Проверь, что номера обозначают верные материалы после замены, удаления или перестановки. Вынеси служебные имена пользователя за пределы промпта. В другой среде отдельно проверь поддержку ссылок на узлы.

## 2. Матрица совместимости

| Задача | Изображения | Видеовход |
|---|---|---|
| Генерация 3–10 с | до 6 референсов | до 3 видеореференсов по ≤3 с |
| Генерация 11–15 с | до 6 референсов | 1 видеореференс ≤3 с |
| Первый и последний кадры | 2 опорных изображения, результат 3–10 с | не требуется |
| Правка | референсные изображения допустимы | исходник до 15 с. Дополнительные видеореференсы запрещены |
| Продолжение по промпту | референсные изображения допустимы | исходный клип или ID хода. Дополнительные видеореференсы запрещены |

Референсное видео задаёт визуальное сходство. Звук игнорируется. Не поручай модели сопоставлять сюжеты нескольких клипов. Для переноса блокинга словами задай направление движения и точку остановки. Проверь их после генерации.

## 3. Формулировки по режимам

**Первый кадр.** `Start with the uploaded image as the opening frame. The curtain lifts slowly, revealing the moon. Keep the camera fixed.`

**Интерполяция.** `Begin on the first image and finish on the second image. In one continuous shot, orbit the fountain clockwise as the light fades.` Сверь композицию и направление движения на обоих концах. Для петли задай один и тот же кадр дважды, проверь скорость на стыке.

**Роли двух референсов.** `Use the first portrait for the courier’s face and hair. Use the second image only for the blue coat, including the silver clasp. She walks across a quiet station at dawn.` Камера свободна выбрать новый начальный кадр.

**Референс движения.** `Use the short video for the dancer’s turn and timing. Use the portrait for her appearance. Keep the stage empty. One continuous wide shot, soft footfalls only.`

**Раскадровка.** `Follow the storyboard in reading order, left to right, top to bottom. Show the full animated scene. No panels, captions or page borders. Keep the same scarf and lighting throughout.` Укажи фактическое направление чтения и распределение действий по секундам. Для точной монтажной последовательности подготовь отдельные шоты.

## 4. Постоянство персонажа

Для новой сцены передавай утверждённый портрет и актуальный костюм. Выдели постоянные признаки лица отдельно от меняющейся одежды. Внутри сцены сохраняй положение реквизита, направление взгляда и свет. Для локальной правки используй `previous_interaction_id` принятого хода и меняй по одному свойству.

Варианты фраз для случая, когда бриф действительно фиксирует все эти детали:

```text
Use the uploaded image as the character identity reference. Preserve the face, hairstyle, glasses, clothing, body proportions.
Keep the same character identity in every shot. Keep the same clothing color, hairstyle, face, and glasses.
```

и на ходе правки: `Do not change the character's face, outfit, or lighting.`

Для намеренной смены костюма убери ограничение на одежду, сохрани форму лица, волосы и выбранную версию персонажа. При конфликте между портретом и позой в раскадровке явно раздели роли этих файлов. Повторно проверь первый, средний и последний кадры.
