# Playground Final Project (Django)

Proyecto final estilo blog desarrollado en **Django** con:

- Home, About
- CRUD de Pages (con CKEditor, imagen y fecha)
- Autenticación: Login, Logout, Signup
- Perfil de usuario con avatar, bio, link y cumpleaños + edición y cambio de contraseña
- App de mensajería simple entre usuarios
- Admin con todos los modelos registrados
- Herencia de templates + Navbar + mensajes
- Uso de CBVs (mínimo 2), mixin y decorador

## Requisitos

- Python 3.10+
- Virtualenv recomendado

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

> ⚠️ **Importante:** No subir `db.sqlite3` ni `media/` al repo. Ya están en `.gitignore`.

## Funcionalidades

- **About:** `/about/`
- **Pages:** `/pages/` (listado, detalle, crear/editar/borrar si estás logueado)
- **Cuentas:** `/accounts/login`, `/accounts/logout`, `/accounts/signup`, `/accounts/profile`, `/accounts/profile/edit`, `/accounts/password_change`
- **Mensajes:** `/messages/` (inbox), `/messages/outbox`, `/messages/compose`

## Requisitos cubiertos

- Herencia de templates en `templates/base.html`
- Mínimo 2 CBVs: CRUD de Pages, vistas de mensajería
- Mixin: `AuthorRequiredMixin` + `LoginRequiredMixin`
- Decorador: `@login_required` en vistas de perfil
- Modelo principal `Page` con: 2 CharField (`title`, `subtitle`), 1 texto enriquecido (`content` CKEditor), 1 imagen (`image`), 1 fecha (`created_at`)
- Mensaje "No hay páginas aún" en listado vacío
- Admin con modelos registrados
- App `accounts` para autenticación, registro y perfil
- App `messaging_app` para mensajería
- README + requirements + .gitignore

## Notas CKEditor

Este proyecto usa `django-ckeditor` solo para el campo enriquecido. Si no quieres usarlo, puedes cambiar `RichTextField` por `TextField`.
# playground_finalsh
