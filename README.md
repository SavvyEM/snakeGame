![Snake — C++ · Qt · Python](.github/project-cover.svg)

Классическая змейка с клавиатурным управлением и отдельным сервером для хранения результатов.

## Управление и рекорды

[Game](game.cpp) обрабатывает нажатия стрелок и запрещает разворот на 180°. [Snake](snake.cpp) отвечает за движение, а [сервер](server.py) хранит и сортирует результаты.

## Запуск

Откройте [snake.pro](snake.pro) в Qt Creator. Для работы сервера укажите свой путь к `scores.txt` в `server.py`, затем запустите `python server.py`.

---

[← SavvyEM](https://github.com/SavvyEM)
