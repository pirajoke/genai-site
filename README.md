# GEN.AI — сайт для генеалогических агентств

Одна статичная страница: `site/index.html` и картинки рядом.
Каждый push в `main`, который меняет `site/`, выкладывает сайт на GitHub Pages
(workflow `.github/workflows/pages.yml`).

- Сайт: https://pirajoke.github.io/genai-site/
- Правки: ветка → PR → merge в `main` (merge = выкладка).
- Музыка карты «Сайт рода»: `site/rod-music.mp3`, своя мелодия, собирается из `shot/music.py`.
  Звучит только после нажатия ▶ или динамика; длина равна ходу карты (`DUR` в `rodmap.js`).
- Проверки (Playwright): `cd shot && npm install && node s21.mjs all && node tl.mjs`
  — переполнение, битые картинки, шрифты, ошибки консоли на 1440 / 820 / 390.

Черновик: цены не утверждены, отзывы помечены «пример».
