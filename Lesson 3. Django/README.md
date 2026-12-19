# Перевірка python
```
python --version
```

# Налаштовуємо віртуальне середовище
```
py -m venv .env
python -m venv .env
python3 -m venv .env
```

# Активація .venv та тестування Django
```
.env\Scripts\activate
source .env/bin/activate

deactivate

python.exe -m pip install --upgrade pip
python3 -m pip install --upgrade pip

python -m pip install Django

py
>>>import django
>>>print(django.get_version())
>>>quit()

python -m django --version

mkdir atb
dir

django-admin startproject mysite atb
```

# Збережу пакети, які є у проекті - Якщо качає з git - їх треба відновити
```
pip freeze
pip freeze > requirements.txt
```
# Запус і перевірка проекта
```
cd atb
python manage.py runserver
py manage.py runserver
```

# Як очисти кеш гіта
```
git rm -r --cached .
git add .
git commit -m ".gitignore is now working"
```

# Як клонувати з git
```
git clone https://github.com/novakvova/PythonWebSPR521.git
cd Lesson 3. Django
python -m venv .env
.env\Scripts\activate
python.exe -m pip install --upgrade pip
pip install -r requirements.txt
cd atb
py manage.py runserver
```

# Працюємо з БД Postgres - .env має бути активований
```
pip install psycopg2-binary
```

## Working users Custom Django
```
py manage.py startapp users
pip install Pillow 
py manage.py makemigrations users
py manage.py migrate
```