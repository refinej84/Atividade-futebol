# Sistema de Visualização de Times (Django)

Este projeto é uma aplicação web desenvolvida com **Django** para exibir informações de times de futebol de forma simples e organizada.

---

## Funcionalidades

* Listagem de times cadastrados
* Exibição em formato simples (tabela ou lista)
* Criação de novos times
* Edição de times existentes
* Exclusão de times
* Interface leve utilizando Bootstrap
* Gerenciamento de dados pelo painel administrativo do Django

---

## Tecnologias utilizadas

* Python
* Django
* SQLite
* HTML5
* CSS3
* Bootstrap 5

---

## Como executar o projeto

### 1. Clone o repositório

git clone [https://github.com/refinej84/Atividade-futebol.git](https://github.com/refinej84/Atividade-futebol.git)
cd Atividade-futebol

---

### 2. Crie e ative o ambiente virtual

python -m venv venv
venv\Scripts\activate

---

### 3. Instale as dependências

pip install -r requirements.txt

---

### 4. Execute as migrações

python manage.py migrate

---

### 5. Crie um superusuário

python manage.py createsuperuser

---

### 6. Inicie o servidor

python manage.py runserver

---

## Acessos

* Aplicação: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
* Admin: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## Estrutura do projeto

```
times/
├── models.py
├── views.py
├── urls.py
├── templates/
    └──times/
├── static/
    ├──imgs/
    └──times
```

---

## Objetivo

Projeto desenvolvido com fins acadêmicos com foco em:

* Estrutura básica do Django
* Integração com banco de dados
* Uso de templates
* Organização de aplicações web

---

## Autora

Jenifer dos Santos Ventura

---

