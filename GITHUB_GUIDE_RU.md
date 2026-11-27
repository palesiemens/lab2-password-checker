# Публикация ЛР № 2 на GitHub (Windows)

Рекомендуемое имя репозитория: `lab2-password-checker`.

## 1. Подготовка

1. Установите Python 3.10 или новее с https://www.python.org/downloads/windows/.
2. При установке Python отметьте `Add Python to PATH`.
3. Установите Git с https://git-scm.com/install/windows/.
4. Закройте и заново откройте PowerShell.
5. Проверьте команды:

```powershell
py --version
git --version
```

Внешние пакеты для программы не нужны. `re`, `urllib` и `unittest` входят в стандартную библиотеку Python.

## 2. Проверьте проект до публикации

Распакуйте архив и откройте PowerShell в папке `LR2_Password_Checker`, где находится `main.py`.

```powershell
py -m unittest discover -s tests -v
py main.py
```

Для поиска в демонстрационном файле используйте путь `data/sample_text.txt`.

## 3. Создайте репозиторий на GitHub

1. Откройте https://github.com/ и войдите в аккаунт `palesiemens`.
2. Нажмите `+` → `New repository`.
3. В поле Repository name укажите `lab2-password-checker`.
4. Выберите `Public`.
5. Не отмечайте создание README, `.gitignore` или License: эти файлы уже есть в проекте.
6. Нажмите `Create repository`.
7. Скопируйте HTTPS-адрес нового репозитория. Он будет похож на `https://github.com/palesiemens/lab2-password-checker.git`.

## 4. Загрузите файлы через Git

Откройте PowerShell в распакованной папке проекта. Например:

```powershell
cd C:\Study\LR2_Password_Checker
```

Инициализируйте Git и настройте автора коммитов:

```powershell
git init -b main
git config user.name "Богданов Даниил Алексеевич"
git config user.email "АДРЕС_ПОЧТЫ_ИЗ_GITHUB"
```

Добавьте файлы и создайте коммит:

```powershell
git add .
git status
git commit -m "Лабораторная работа № 2: проверка паролей"
```

Подключите созданный GitHub-репозиторий (вставьте свой точный URL):

```powershell
git remote add origin https://github.com/palesiemens/lab2-password-checker.git
git remote -v
git push -u origin main
```

Если GitHub попросит авторизацию, подтвердите вход через браузер. Не вводите пароль от GitHub в исходные файлы проекта.

## 5. Как должен выглядеть репозиторий

```text
lab2-password-checker/
├── data/
│   └── sample_text.txt
├── docs/
│   ├── ЛР2_Отчет_Вариант_4.docx
│   ├── ЛР2_Отчет_Вариант_4.pdf
│   └── defense_questions.md
├── prototypes/
│   ├── password_flow.dot
│   └── password_flow.png
├── tests/
│   ├── test_password_checker.py
│   └── test_web_reader.py
├── .gitignore
├── GITHUB_GUIDE_RU.md
├── README.md
├── main.py
├── password_checker.py
└── web_reader.py
```

## 6. Проверьте публикацию

1. Откройте страницу репозитория в браузере.
2. Убедитесь, что он `Public`.
3. Проверьте, что GitHub показывает README под списком файлов.
4. Откройте папки `tests`, `docs`, `data` и `prototypes`.
5. Откройте репозиторий в режиме инкогнито: файлы должны быть видны без входа.
6. В PowerShell выполните `git status`. После публикации он должен сообщать, что рабочее дерево чистое.

## 7. Добавьте ссылку в отчёт

После создания репозитория откройте DOCX из папки `docs` и в подразделе 3.8 «Работа с системой контроля версий» замените строку-заполнитель на фактический адрес:

`https://github.com/palesiemens/lab2-password-checker`

Сохраните DOCX, экспортируйте PDF заново, замените оба файла в `docs`, затем выполните:

```powershell
git add docs
git commit -m "Добавлена ссылка на GitHub в отчет"
git push
```

Перед сдачей убедитесь, что DOCX и PDF на GitHub содержат одинаковую ссылку.
