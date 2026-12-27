Запуск: розпакуйте архів і відкрийте index.html.
Telegram: впишіть юзернейм кав'ярні у TG_USER (js/main.js). Бот не потрібен. Токен бота не можна вставляти в код сайту.
Відео вже обрізані й без звуку. Приклад нарізки (-ss початок, -t тривалість у секундах):
ffmpeg -ss 15.8 -t 12 -i input.mp4 -an -vf scale=720:-2 -c:v libx264 -crf 28 -movflags +faststart output.mp4
video_1 (бариста і напій): video_1_cut 0 + 7.8
video_2 (довге, 59 с): video_2_hero 0 + 13.5, video_2_latte 15.8 + 12
video_3 (вершки з карамеллю): video_3_cut 0 + 4.1

Фото й відео лежать в assets/: замініть файл з тією ж назвою. build.py генерує всі 7 HTML (python3 build.py); після ручних правок HTML не запускайте його.
