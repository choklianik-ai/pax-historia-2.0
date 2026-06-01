# Pax Historia 2.0 🌍

Веб-симулятор стран с возможностью создания и управления странами, регионами и проектами.

## 🚀 Функциональность

- ✅ Регистрация и вход пользователей
- ✅ Создание и управление странами
- ✅ Выбор и управление регионами
- ✅ Создание пользовательских проектов на любую тему
- ✅ Система статистики (население, ВВП, стабильность)
- ✅ Dashboard с информацией о стране

## 🛠️ Требования

- Python 3.8+
- MongoDB
- Flask

## 📦 Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/choklianik-ai/pax-historia-2.0.git
cd pax-historia-2.0
```

2. Создайте виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate  # На Windows: venv\Scripts\activate
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Создайте файл .env:
```bash
cp .env.example .env
```

5. Убедитесь, что MongoDB запущена на localhost:27017

6. Запустите приложение:
```bash
python app.py
```

7. Откройте браузер и перейдите на http://localhost:5000

## 📁 Структура проекта

```
pax-historia-2.0/
├── app.py                 # Главное приложение Flask
├── config.py              # Конфигурация
├── requirements.txt       # Зависимости Python
├── models/                # Модели данных
│   ├── user.py
│   ├── country.py
│   └── project.py
├── routes/                # Маршруты (blueprints)
│   ├── auth.py
│   ├── country.py
│   └── project.py
├── templates/             # HTML шаблоны
│   ├── base.html
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── create_country.html
│   ├── regions.html
│   ├── create_project.html
│   ├── projects_list.html
│   └── dashboard.html
└── static/                # Статические файлы
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## 🎮 Как использовать

1. **Зарегистрируйтесь** - создайте новый аккаунт
2. **Создайте страну** - добавьте название, описание и выберите регионы
3. **Управляйте странами** - просматривайте статистику и информацию
4. **Создавайте проекты** - реализуйте свои идеи на любую тему

## 🔒 Безопасность

- Пароли хешируются с помощью Werkzeug
- Используется сессионная аутентификация
- Изменяйте SECRET_KEY в production!

## 🚀 Развитие проекта

Возможные улучшения:
- Система боевых действий между странами
- Более сложная система развития регионов
- Игровой баланс и механики
- Мультиплеер функции
- Достижения и рейтинги
- REST API
- WebSocket для real-time обновлений

## 📝 Лицензия

MIT License

## 👨‍💻 Автор

Choklianik AI

## 💬 Контакты

Если у вас есть вопросы или предложения, создайте Issue или Pull Request!
