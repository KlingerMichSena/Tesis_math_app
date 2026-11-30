# Simulador de Fluidos para Medios Porosos en Capas

Herramienta computacional libre, desarrollada en el semillero de investigación **Applisciences** de la Institución Universitaria Antonio José Camacho, para simular el desplazamiento unidimensional de espuma en un medio poroso de dos capas. Resuelve el modelo con los esquemas de **Crank-Nicolson** y de **diferencias finitas** y presenta los resultados en una aplicación web hecha con Django.

![Pruebas](https://github.com/KlingerMichSena/Tesis_math_app/actions/workflows/pruebas.yml/badge.svg)

- **Aplicación desplegada:** <URL pública>
- **Autores:** Michell Klinger Giraldo y Alcides Narváez Matabajoy
- **Director:** Andrés Julián Castrillón Vásquez · **Codirectora:** María Doneya Restrepo Velarde

## Licencia

Este proyecto se distribuye bajo la licencia **MIT**. Consulte el archivo [LICENSE](LICENSE).

## Requisitos

- Python 3.12 o superior
- PostgreSQL 16 o superior
- Git

## Instalación local

```bash
# 1. Clonar el repositorio
git clone https://github.com/KlingerMichSena/Tesis_math_app.git
cd Tesis_math_app

# 2. Crear y activar el entorno virtual
python -m venv venv
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Linux o macOS:
source venv/bin/activate

# 3. Instalar las dependencias
pip install -r requirements.txt

# 4. Configurar las variables de entorno
#    Copie .env.example como .env y complete sus valores
#    Windows: copy .env.example .env     Linux/macOS: cp .env.example .env

# 5. Crear la base de datos en PostgreSQL (una sola vez)
#    psql -U postgres -c "CREATE DATABASE tesis_math_db;"

# 6. Crear las tablas y el usuario administrador
python manage.py migrate
python manage.py createsuperuser

# 7. Iniciar el servidor y abrir http://127.0.0.1:8000/
python manage.py runserver
```

## Variables de entorno

| Variable | Descripción |
| --- | --- |
| `DJANGO_SECRET_KEY` | Clave secreta de Django. Nunca se publica. |
| `DJANGO_DEBUG` | `True` solo en desarrollo; `False` en el servidor. |
| `DJANGO_ALLOWED_HOSTS` | Dominios permitidos, separados por comas. |
| `DATABASE_URL` | Conexión a PostgreSQL: `postgres://usuario:contraseña@servidor:5432/base`. |

## Pruebas automatizadas

```bash
python manage.py test
```

Las pruebas del núcleo numérico (`core/tests.py`) verifican la malla, la velocidad del frente frente a la solución teórica y la concordancia entre los dos métodos. Las pruebas de `web/tests.py` verifican el registro, el inicio de sesión y la protección del simulador. Se ejecutan automáticamente en GitHub Actions con cada `push`.

## Estructura

```
core/            Núcleo numérico (simulador.py: Crank-Nicolson; df_simulador.py: diferencias finitas)
web/             Aplicación web: vistas, formularios, usuarios y plantillas
tesis_math_app/  Configuración del proyecto Django
```

## Cómo citar

Klinger Giraldo, M., y Narváez Matabajoy, A. (2026). *Desarrollo de herramienta computacional y matemática para el modelamiento de fluidos en medios porosos* [Trabajo de grado]. Institución Universitaria Antonio José Camacho.
