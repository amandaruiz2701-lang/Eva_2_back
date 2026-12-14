# HadaSalon

Aplicación web y API REST para gestionar las citas y fichas de atención de **HadaSalon**, un espacio integral de belleza inspirado en la calma y el cuidado personal. Ofrece servicios capilares (corte, colorimetría, nutrición y permanentes) y estéticos (uñas acrílicas, depilación, lifting de pestañas y definición de cejas).

Proyecto de la asignatura Backend (Inacap). Autora: Amanda Ruiz.

La presentación completa de la empresa, la problemática y los requerimientos están en el documento [`HadaSalon.docx`](HadaSalon.docx).

## Problema y solución

**Problema:** el agendamiento y el control de atenciones se hacía de forma manual, por redes sociales y teléfono. Esto provocaba pérdida de información, errores al anotar cobros o tiempos, y no existía un respaldo central de la ficha técnica de cada atención (fórmulas, observaciones) ni de las fotos de referencia y resultado.

**Solución:** una aplicación conectada a MySQL que centraliza las citas y permite crear, leer, actualizar y eliminar registros, incluyendo la fotografía de referencia (antes) y del resultado (después). En esta cuarta evaluación, los servicios de datos de la tabla de citas se exponen además como una **API RESTful**.

## Proceso de una cita

1. La clienta se registra e inicia sesión.
2. Agenda una cita eligiendo servicio y fecha, y puede adjuntar una foto de referencia. La cita queda en estado **Pendiente**.
3. La administradora del salón ve todas las citas y las **confirma** (estado **Confirmada**).
4. Durante o después de la atención se actualiza la ficha: observaciones, fórmula utilizada y foto del resultado.
5. Si se cancela, la cita se elimina y también se borran sus fotos del servidor.

## Modelo de datos

**Servicio:** `nombre`, `descripcion`, `duracion_minutos`, `costo` y `estilista` (opcional).

**Cita:**
- `cliente`: usuario de Django (opcional).
- `servicio`: relación con un Servicio.
- `fecha_cita`, `estado` y `observaciones` (opcional).
- `imagen_antes` e `imagen_despues`: fotografías opcionales de referencia y de resultado.

La duración, el costo y el estilista pertenecen al servicio, y cada cita se asocia a uno.

## Tecnologías

- Python y Django 6.1
- Django REST framework 3.18.3
- MySQL (conexión con PyMySQL)
- Pillow (manejo de imágenes)
- Clientes HTTP para pruebas: Postman y Bruno

## Instalación

Requisitos: Python, MySQL corriendo y Git.

```bash
git clone https://github.com/amandaruiz2701-lang/Eva_2_back.git
cd Eva_2_back

python -m venv venv
# Windows:
venv\Scripts\activate
# Mac o Linux:
source venv/bin/activate

pip install -r requirements.txt
```

Crea la base de datos en MySQL:

```sql
CREATE DATABASE hadasalon;
```

Revisa en `hadasalon/settings.py` la sección `DATABASES` (usuario, contraseña, host y puerto) y ajústala a tu instalación de MySQL. Luego:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**Datos iniciales:** entra a `http://127.0.0.1:8000/admin/` y crea al menos un **Servicio**. Sin un servicio no se puede crear una cita, porque cada cita se asocia a uno.

## Sitio web

| Ruta | Descripción |
|---|---|
| `/` | Página de inicio |
| `/login/` y `/registro/` | Acceso y registro de clientas |
| `/citas/` | Listado y gestión de citas |
| `/admin/` | Administración de Django |

## API REST

Base: `http://127.0.0.1:8000/api/`

| Método | Ruta | Acción | Códigos |
|---|---|---|---|
| GET | `/api/citas/` | Lista todas las citas | 200 |
| POST | `/api/citas/` | Crea una cita | 201, 400 |
| GET | `/api/citas/<id>/` | Detalle de una cita | 200, 404 |
| PUT | `/api/citas/<id>/` | Actualiza una cita | 200, 400, 404 |
| DELETE | `/api/citas/<id>/` | Elimina la cita y sus fotos | 204, 404 |

### Campos de una cita

| Campo | Tipo | Obligatorio |
|---|---|---|
| `servicio` | id de un Servicio existente | Sí |
| `fecha_cita` | fecha en formato `AAAA-MM-DD` | Sí |
| `estado` | texto (máx. 30), por ejemplo `Pendiente` | Sí |
| `cliente` | id de un usuario | No |
| `imagen_antes` | archivo de imagen | No |
| `imagen_despues` | archivo de imagen | No |
| `observaciones` | texto | No |

Como la petición incluye archivos, se envía como `multipart/form-data` (form-data en Postman y Multipart Form en Bruno). Las imágenes se guardan en la carpeta `imagenes/` y se sirven desde `/imagenes/`.

### Ejemplo: crear una cita (POST)

Campos del form-data:

```
servicio        = 1
fecha_cita      = 2026-12-20
estado          = Pendiente
observaciones   = Tono rubio ceniza
imagen_antes    = (archivo)
```

Respuesta `201 Created` con la cita creada, su `id` y la ruta de la foto.

## Pruebas con clientes HTTP

La API se probó con **Postman** y con **Bruno**, usando una variable `base_url = http://127.0.0.1:8000`.

- **Postman:** colección exportada en `Postman/HadaSalon API.postman_collection.json`. Se importa desde Postman con *Import*.
- **Bruno:** colección en la carpeta `HadaSalonApi/`. Se abre desde Bruno con *Open Collection* y se selecciona el environment `Local`.

Peticiones incluidas en ambas colecciones:

| Petición | Resultado esperado |
|---|---|
| Listar citas | 200 |
| Detalle de una cita | 200 |
| Crear cita (con foto) | 201 |
| Actualizar cita | 200 |
| Borrar cita | 204 |

Los ids de las peticiones de detalle, actualizar y borrar corresponden a citas de prueba; si ya no existen, cámbialos por el id de una cita existente.

## Estructura de la API

- `agenda/models.py`: modelos `Servicio` y `Cita` (con dos campos de imagen).
- `agenda/serializers.py`: `CitaSerializer`, que convierte entre el modelo y JSON.
- `agenda/api_views.py`: vistas basadas en funciones con `@api_view` (lista y detalle).
- `agenda/api_urls.py`: rutas de la API, incluidas en `hadasalon/urls.py` bajo el prefijo `api/`.

## Alcance

En esta etapa la API no exige autenticación, siguiendo el contenido de la unidad. La autenticación por token es un paso siguiente.