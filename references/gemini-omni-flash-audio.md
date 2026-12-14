# Gemini Omni 1.2 Flash — звук, диалог и музыка

Проверено 14 декабря 2026 по [инструкции по звуку](https://ai.google.dev/gemini-api/docs/omni#prompting-audio), [ограничениям](https://ai.google.dev/gemini-api/docs/omni#limitations) и [примерам Google](https://github.com/google-gemini/gemini-skills/blob/main/skills/gemini-omni-flash-api/SKILL.md).

## 1. Прямой Gemini API

Видео генерируется с нативным звуком. Задавай речь, шумы и музыку в тексте промпта. Отдельные аудиофайлы и аудиореференсы не поддерживаются. Звук видеореференса игнорируется. В правке видео-источника существующая дорожка может сохраниться с изменениями. Редактирование голоса не поддерживается.

## 2. Что описать

Укажи источник звука, расстояние, момент появления, динамику и приоритет относительно речи. Если звук нейтрален, достаточно одного предложения. Для гарантированно немого файла удали дорожку из финальной копии и проверь результат.

## 3. Как отделить звук

`Sound design:` — необязательная фраза в тексте.

```text
…Sunbeams illuminate dust motes in the air. Sound design: Gentle breeze, distant bird chirps. No dialogue.
```

Префиксы `Dialogue:` / `SFX:` / `Ambient:` ходят по гайдам практиков и работают, но **не документированы и не имеют привилегий**. Ни один префикс не обязателен. Документированная форма — обычные предложения; Cloud-гайд рекомендует *«separate sentences in your prompt to describe the audio»*.

## 4. Тишина и негативы

Mute нет. Только негативы в промпте — вот строки самого Google:

```text
No dialogue
No embellishments
No extra sound effects
No dialogue or voiceover.
No text overlay on screen.
No music, just realistic real world sound.
Don't add text.
```

Полный пример из cookbook: `A peaceful campfire glowing softly in a misty forest at dusk. No dialogue or voiceover. No text overlay on screen.`

**Промпт не гарантирует полную тишину.** `No music, no dialogue` плюс упоминание только room tone даёт чистую подложку, но не тишину.

## 5. Диалог

В API-гайде Omni **секции про диалог нет вообще** — диалог там фигурирует только как то, что подавляют. Синтаксис берётся из Cloud-гайда по видеопромптам и гайда DeepMind по Omni.

**Паттерн:**

```text
<визуальное описание говорящего> says/replies/whispers [+ подача]: "<точная реплика>"
```

Личность несёт **именная группа**, а не метка спикера. Именно это заставляет реплику лечь на нужное лицо. Синтаксиса `SPEAKER_1:` **нет**, тегов персонажей нет, формата сценария нет, разметки `<speaker>` нет.

Пример Google на двух говорящих:

```text
A medium shot in a dimly lit interrogation room. The seasoned detective says: Your story has holes. The nervous informant, sweating under a single bare bulb, replies: I'm telling you everything I know. The only other sounds are the slow, rhythmic ticking of a wall clock and the faint sound of rain against the window
```

Пример DeepMind, с кавычками, внутри расширения:

```text
The man in the blue sweater replies: "Did your father go out on the boat too?"
The camera pulls back in one continuous movement as he continues his story: "He used to say that this harbour had a soul. And that the boats were a part of us." The music swells.
```

Ещё диалоговые промпты авторства Google:

```text
Camera slightly pans and we now see she is talking to a man with curly hair, we see man's back, he says "I see it too" dramatic music score
He then stands up walks around the desk to the camera and says "what would you choose?"
```

Правила практиков, совпадающие с употреблением Google:

- **Цитируй реплику дословно**, в прямых кавычках. Пересказ (`the character says something about lunch`) даст несвязанную импровизацию.
- **Называй подачу** — «calm conversational», «hurried whisper», «firm and clear».
- Держи реплики **короткими** — до ~20 слов на 10-секундный клип.
- Пиши диалог **внутри одного связного описания сцены**. Не разбивай 10-секундный промпт на «Shot 1 / Shot 2 / Shot 3».

Проверенный промпт на двух говорящих, где обе реплики легли:

```text
Cinematic night scene inside a rain-streaked parked car. A weary detective in a damp overcoat sits in the driver seat staring through the windshield at a neon-lit storefront. He exhales, then says quietly: "We were never supposed to find her here." The passenger, a younger officer, turns and replies: "Then why did you look?" Rain patters on the roof, distant traffic hum. Anamorphic lens, teal and amber grade, shallow focus, subtle handheld movement. Film grain, photorealistic.
```

**Lip sync Google нигде не называет** — ни как функцию, ни как настройку, ни как ручку. Он эмерджентен из совместного прохода. Ближайшее официальное свидетельство — строка бенчмарка DeepMind о лидирующих результатах по **Speech Adherence** на reference-to-video. Не обещай точность липсинка.

Связка с навыком: актёрскую задачу по-прежнему строй через `tig-acting-task.md`, но результат укладывай в эту грамматику реплики, а не в отдельный блок.

## 6. Музыка

Параметра нет. Только промпт, и Google отмечает музыку как случай, где промпт важнее всего.

- Жанр / энергия: `high energy techno beat`
- Диегетическая рамка: `a low tinny radio broadcast in the background, playing a song`
- Настроение: `calm background music` · `upbeat music` · `Accompanied by calm smooth music.` · `dramatic music score`
- Тайминг: `At 5s the chorus starts in the background audio.`
- При расширении: `The music continues into the chorus` · `The music swells.`

**Синхронизация музыки с картинкой — заявленная сильная сторона** и адресуется промптом:

```text
The lights of the apartments start turning on in sync with the music.
Add harp sounds synchronized to when I touch each fern leaf.
Continuous walking, continuous audio, and style shifts in perfect sync to the beat of the audio.
Coordinate the video cuts to occur on beat drops.
```

Управления BPM, тональностью и стемами нет, разделённых стемов на выходе нет, управления длиной музыки нет.

## 7. SFX и ambience

Тот же прозаический канал. Таксономия Cloud-гайда:

- **Sound effects** — «the sound of a phone ringing», «soft house sounds, the creak of a closet door, and a ticking clock»
- **Ambient noise** — «the sounds of city traffic and distant sirens», «the quiet hum of an office»

Паттерн, надёжно подавляющий музыкальную подложку по умолчанию с сохранением фоли — **назови каждый звук поимённо, затем закрой негативами**:

```text
…the tiny click of a screwdriver tip seating into a screw head, the soft brush of a loupe being lifted, the quiet metallic whisper of tweezers placing a ruby jewel, the gentle steady ticking of the watch mechanism, and a low warm room tone underneath. No music, no dialogue.
```

Поведение по умолчанию, если о звуке не сказано ничего: ambience комнаты + недиегетическая музыка под кинематографичными кадрами + отсутствие диалога.

## 8. Замена звуковой среды

Для полного пересоздания звука подготовь отдельную копию видео без аудиопотока. Не перезаписывай оригинал. Загрузи копию и опиши требуемое звучание.

```bash
ffmpeg -n -i original.mp4 -an -c:v copy silent.mp4
```

Если дорожку нужно сохранить точно, отложи её для последующего монтажа. Проверь длительность, начало речи и расхождение по кадрам.

## 9. Речь в продолжении

Для загруженного фрагмента с говорящим человеком недоступна генерация дополнительного диалога при продолжении. Возможен фрагмент без новой речи. Для ранее сгенерированного видео Omni поддерживает продолжение с речью через `previous_interaction_id`. Детали — [правка и продолжение](gemini-omni-flash-edit-extend.md).

## 10. Язык и голос

Сохраняй утверждённые реплики без перевода и в кавычках. Проверь произношение имён, язык и синхронизацию. Идентификаторы голоса из сторонней среды не переноси в Gemini API. Если требуется заранее выбранный голос, подготовь отдельную дорожку с помощью `zauran-voice-director`.

## 11. Сведение

Сравни несколько клипов на слух и по измерителю уровня. Обработай скачки громкости, проверь фон и пики на стыках. Не принимай отдельные замеры ранних версий за спецификацию модели.
