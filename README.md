#  DZ32 — Настройка Nginx для Python-приложений

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Nginx](https://img.shields.io/badge/Nginx-1.24+-green.svg)](https://nginx.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-teal.svg)](https://fastapi.tiangolo.com/)
[![Status](https://img.shields.io/badge/Status-Completed-brightgreen.svg)]()

**Автор:** Виктор Куличенко  
**Занятие:** #32 — Настройка Nginx  
**Статус:** ✅ Завершено  
**Результат теста:** ✅ 20/20 правильных ответов

---

## 📌 О теме

Тема посвящена настройке веб-сервера **Nginx** для работы с Python-приложениями (FastAPI). Рассмотрены основы установки и конфигурации Nginx, настройка виртуальных хостов, проксирование запросов, раздача статических файлов и установка SSL-сертификатов.

### 🎯 Ключевые навыки:
- ✅ Установка и базовая настройка Nginx
- ✅ Проксирование запросов на FastAPI-приложение
- ✅ Раздача статических файлов
- ✅ Настройка SSL/TLS (HTTPS)
- ✅ Виртуальные хосты и редиректы
- ✅ Rate limiting и защита от DDoS
- ✅ Кэширование статики

---

## 📝 Тест: Настройка Nginx (20 вопросов)


<summary><b>📋 Показать все ответы с пояснениями</b></summary>

| № | Вопрос | Ответ | Пояснение |
|---|--------|-------|-----------|
| 1 | Какая команда в Nginx используется для проверки конфигурации на ошибки? | **B** | `nginx -t` — стандартная команда для тестирования синтаксиса конфигов |
| 2 | Что из перечисленного позволяет проксировать запросы от клиента на внутреннее приложение в Nginx? | **A** | Директива `location` с параметром `proxy_pass` внутри блока |
| 3 | Какая директива в конфигурации Nginx задает максимальный размер загружаемых файлов? | **A** | `client_max_body_size` — ограничивает размер тела запроса |
| 4 | Что произойдет, если сервер Nginx не будет иметь доступа к директории для раздачи статических файлов? | **B** | Возникнет ошибка **403 Forbidden** (или 404, если файл не найден) |
| 5 | Какая из следующих директив является обязательной для обеспечения HTTPS в Nginx? | **B** | `ssl_certificate` — указывает путь к SSL-сертификату |
| 6 | Что делает директива `proxy_set_header` в конфигурации Nginx? | **B** | Устанавливает/переопределяет заголовки, передаваемые на backend-сервер |
| 7 | Какую команду следует использовать для перезапуска Nginx после изменения конфигурации? | **A** | `systemctl restart nginx` — полный перезапуск службы |
| 8 | Какая директива в конфигурации Nginx отвечает за включение SSL/TLS? | **B** | `listen 443 ssl` — включает прослушивание HTTPS-порта с SSL |
| 9 | Для чего используется директива `limit_req` в конфигурации Nginx? | **B** | Ограничивает скорость запросов с одного IP-адреса (rate limiting) |
| 10 | Что делает директива `server_name` в конфигурации Nginx? | **B** | Определяет доменное имя (или IP), на которое отвечает виртуальный хост |
| 11 | Что будет происходить, если директива `proxy_pass` указана с неверным адресом? | **B** | Возникнет ошибка **502 Bad Gateway** — Nginx не может связаться с backend |
| 12 | Какое из следующих действий выполняет директива `rewrite` в Nginx? | **A** | Перезаписывает URL запроса по регулярному выражению |
| 13 | Как настроить проксирование запросов с Nginx на сервер, работающий на порту 8000? | **A** | `proxy_pass http://localhost:8000;` |
| 14 | Что из следующего является причиной ошибки 413 Request Entity Too Large в Nginx? | **B** | Размер загружаемого файла превышает `client_max_body_size` |
| 15 | Как настроить кэширование статики в Nginx для ускорения загрузки? | **A** | Директива `expires` задаёт время хранения в кэше браузера |
| 16 | Как настроить редирект с HTTP на HTTPS в Nginx? | **B** | `return 301 https://$host$request_uri;` в блоке `server` для порта 80 |
| 17 | Какая из этих команд является правильной для установки Nginx на Ubuntu? | **A** | `sudo apt-get install nginx` — стандартный пакетный менеджер Debian/Ubuntu |
| 18 | Какие настройки в Nginx могут помочь избежать DDoS-атак с использованием частых запросов? | **B** | `limit_req_zone` + `limit_req` — rate limiting на уровне зоны |
| 19 | Что делает директива `try_files` в Nginx? | **A** | Проверяет существование файлов по очереди и отдаёт первый найденный (или fallback) |
| 20 | Какую роль играет директива `include` в конфигурации Nginx? | **A** | Включает внешний конфигурационный файл в текущий контекст |



---

## ️ Практические примеры конфигурации Nginx

### 1. Базовая настройка проксирования на FastAPI

```nginx
server {
    listen 80;
    server_name example.com www.example.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## 2. Раздача статических файлов

``` nginx
server {
    listen 80;
    server_name example.com;

    location /static/ {
        alias /var/www/myapp/static/;
        expires 30d;
        add_header Cache-Control "public, no-transform";
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
    }
}
```

## 3. Настройка HTTPS с SSL-сертификатом
``` nginx
server {
    listen 443 ssl http2;
    server_name example.com;

    ssl_certificate /etc/letsencrypt/live/example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    location / {
        proxy_pass http://127.0.0.1:8000;
    }
}
```

## 4. Редирект HTTP → HTTPS

``` nginx

server {
    listen 80;
    server_name example.com;
    return 301 https://$host$request_uri;
}
``` 

## 5. Rate Limiting (защита от DDoS)

```nginx

# В контексте http:
limit_req_zone $binary_remote_addr zone=mylimit:10m rate=10r/s;

server {
    listen 80;
    server_name example.com;

    location / {
        limit_req zone=mylimit burst=20 nodelay;
        proxy_pass http://127.0.0.1:8000;
    }
}
```

## 6. Ограничение размера загружаемых файлов

```nginx

server {
    listen 80;
    client_max_body_size 10M;  # Максимум 10 МБ

    location /upload {
        proxy_pass http://127.0.0.1:8000;
    }
}
```
## 🔧 Полезные команды Nginx

| Команда | Описание |
|---------|----------|
| `nginx -t` | Проверка синтаксиса конфигурации |
| `nginx -s reload` | Мягкая перезагрузка конфигов без простоя |
| `nginx -s stop` | Быстрая остановка сервера |
| `nginx -s quit` | Плавное завершение работы |
| `systemctl restart nginx` | Полный перезапуск службы |
| `systemctl status nginx` | Проверка статуса службы |
| `nginx -v` | Показать версию Nginx |
| `tail -f /var/log/nginx/error.log` | Просмотр логов ошибок в реальном времени |

---

## 📂 Структура конфигурации Nginx

```text
/etc/nginx/
├── nginx.conf                 # Главный конфигурационный файл
├── sites-available/           # Доступные виртуальные хосты
│   └── myapp.conf             # Конфиг вашего приложения
├── sites-enabled/             # Активные виртуальные хосты (симлинки)
│   └── myapp.conf -> ../sites-available/myapp.conf
├── conf.d/                    # Дополнительные конфиги
├── ssl/                       # SSL-сертификаты
│   ├── fullchain.pem
│   └── privkey.pem
├── logs/
│   ├── access.log             # Логи доступа
│   └── error.log              # Логи ошибок
└── modules-enabled/           # Включённые модули

```
## 1. Архитектура приложения (UML)

``` mermaid 
classDiagram
    class User {
        +int id
        +string username
        +string email
        +string hashed_password
        +bool is_admin
        +relationship orders
    }
    
    class Product {
        +int id
        +string name
        +string description
        +float price
        +string image_url
    }
    
    class Order {
        +int id
        +int user_id
        +int product_id
        +int quantity
        +string status
        +relationship user
        +relationship product
    }
    
    class JWT {
        +string access_token
        +string token_type
        +int expires_in
    }
    
    User "1" *-- "0..*" Order : places
    Product "1" *-- "0..*" Order : contains
    User ..> JWT : authenticates
```

##  2. Поток создания заказа (Sequence Diagram)

```mermaid

sequenceDiagram
    participant Client as Клиент
    participant API as FastAPI API
    participant Auth as JWT Auth
    participant DB as SQLite DB
    
    Client->>API: POST /auth/token
    API->>DB: Проверка пользователя
    DB-->>API: Данные пользователя
    API->>Auth: Генерация JWT токена
    Auth-->>API: access_token
    API-->>Client: 200 OK + Token
    
    Client->>API: POST /orders/ (с токеном)
    API->>Auth: Валидация токена
    Auth-->>API: ✅ Пользователь авторизован
    API->>DB: Проверка товара
    DB-->>API: Товар найден
    API->>DB: INSERT INTO orders
    DB-->>API: Заказ создан
    API-->>Client: 201 Created
```

##  3. Архитектура системы (Component Diagram)

```mermaid
graph TB
    subgraph Client["️ Клиентская часть"]
        Browser[Веб-браузер / API Client]
    end
    
    subgraph FastAPI["🚀 FastAPI Приложение"]
        Router[API Routers]
        Auth[Auth Module]
        Security[Security JWT]
        Models[SQLAlchemy Models]
        Schemas[Pydantic Schemas]
    end
    
    subgraph Database["💾 База данных"]
        SQLite[(SQLite Async)]
    end
    
    Browser -->|HTTP Requests| Router
    Router -->|Auth Routes| Auth
    Router -->|Product Routes| Models
    Router -->|Order Routes| Models
    Auth -->|Validate Token| Security
    Models -->|Async Queries| SQLite
    Schemas -->|Validate Data| Router
    
    style FastAPI fill:#009688,stroke:#333,stroke-width:2px,color:#fff
    style Database fill:#2196F3,stroke:#333,stroke-width:2px,color:#fff
    style Client fill:#FF9800,stroke:#333,stroke-width:2px,color:#fff
```

##  4. CRUD операции (Flow Chart)
```mermaid

graph LR
    Start([Начало]) --> Auth{Авторизован?}
    Auth -->|Нет| Login[POST /auth/token]
    Login --> GetToken[Получить JWT токен]
    GetToken --> Auth
    Auth -->|Да| Choice{Выбор операции}
    
    Choice -->|Products| ProdCRUD[CRUD Products]
    Choice -->|Orders| OrderCRUD[CRUD Orders]
    
    ProdCRUD --> GetP[GET /products]
    ProdCRUD --> CreateP[POST /products<br/>Admin only]
    ProdCRUD --> UpdateP[PUT /products/id<br/>Admin only]
    ProdCRUD --> DeleteP[DELETE /products/id<br/>Admin only]
    
    OrderCRUD --> GetO[GET /orders/my]
    OrderCRUD --> CreateO[POST /orders]
    OrderCRUD --> GetAll[GET /orders/all<br/>Admin only]
    
    GetP --> End([Конец])
    CreateP --> End
    UpdateP --> End
    DeleteP --> End
    GetO --> End
    CreateO --> End
    GetAll --> End
    
    style Start fill:#4CAF50,stroke:#333,stroke-width:2px,color:#fff
    style End fill:#f44336,stroke:#333,stroke-width:2px,color:#fff
    style Auth fill:#FFC107,stroke:#333,stroke-width:2px
    style Choice fill:#2196F3,stroke:#333,stroke-width:2px,color:#fff
```

##  5. Модель безопасности (Security Flow)

```mermaid    

stateDiagram-v2
    [*] --> Unauthenticated: Запрос к API
    
    Unauthenticated --> Login: POST /auth/register
    Unauthenticated --> Login: POST /auth/token
    
    Login --> TokenGenerated: Успешная аутентификация
    TokenGenerated --> Authenticated: Получить JWT токен
    
    Authenticated --> AccessProtected: Запрос с Authorization header
    AccessProtected --> ValidateToken: Проверка JWT токена
    
    ValidateToken --> TokenValid: Токен валиден
    ValidateToken --> TokenInvalid: Токен невалиден/истек
    
    TokenValid --> CheckPermissions: Проверка прав доступа
    CheckPermissions --> AdminOnly: Требуется is_admin=True
    CheckPermissions --> UserOnly: Достаточно авторизации
    
    AdminOnly --> AccessGranted: Пользователь админ
    AdminOnly --> AccessDenied: Пользователь не админ
    
    UserOnly --> AccessGranted
    
    AccessGranted --> ExecuteAction: Выполнение действия
    ExecuteAction --> [*]
    
    TokenInvalid --> AccessDenied
    AccessDenied --> [*]
    
    note right of TokenGenerated
        Токен содержит:
        - sub (username)
        - exp (expiration)
    end note
    
    note right of ValidateToken
        Проверяется:
        - Подпись токена
        - Срок действия
    end note
```

##  6. Структура базы данных (ER Diagram)

``` mermaid

erDiagram
    USERS ||--o{ ORDERS : places
    PRODUCTS ||--o{ ORDERS : contains
    
    USERS {
        int id PK
        string username UK
        string email UK
        string hashed_password
        boolean is_admin
    }
    
    PRODUCTS {
        int id PK
        string name
        string description
        float price
        string image_url
    }
    
    ORDERS {
        int id PK
        int user_id FK
        int product_id FK
        int quantity
        string status
    }

```

## 🎯 Ключевые выводы

### 1. Проксирование
- Nginx работает как **reverse proxy** между клиентом и FastAPI.
- Обязательно передавайте заголовки через `proxy_set_header`.
- Используйте `proxy_pass http://127.0.0.1:8000;` для локального приложения.

### 2. Безопасность
- Всегда используйте HTTPS (`listen 443 ssl`).
- Настраивайте редирект с HTTP на HTTPS (`return 301`).
- Ограничивайте размер загружаемых файлов (`client_max_body_size`).

### 3. Производительность
- Кэшируйте статику через `expires` и `Cache-Control`.
- Используйте `try_files` для эффективной раздачи файлов.
- Включайте gzip-сжатие для текстовых ответов.

### 4. Защита
- Rate limiting через `limit_req_zone` защищает от DDoS.
- Правильные права доступа к директориям предотвращают 403 ошибки.
- Регулярно проверяйте конфиги через `nginx -t`.

---

## 🛠️ Стек технологий

| Технология | Версия | Назначение |
|------------|--------|------------|
| **Nginx** | 1.24+ | Веб-сервер / Reverse Proxy |
| **FastAPI** | 0.100+ | Python backend-фреймворк |
| **Python** | 3.10+ | Язык программирования |
| **SSL/TLS** | TLS 1.2/1.3 | Шифрование соединений |
| **Ubuntu** | 22.04+ | Операционная система |

---

## 👤 Автор

**Viktor Kulichenko**  
*Software Engineer / Information Security Specialist*  
[GitHub](https://github.com/VictorKVS)

---

*© 2026 Виктор Куличенко. Проект выполнен в рамках курса "Python-разработчик I".*
