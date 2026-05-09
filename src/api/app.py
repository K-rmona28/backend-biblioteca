from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.database.config import engine, Base

#immportamos entidades

from src.entities.Autor import Autor
from src.entities.Categoria import Categoria
from src.entities.Editorial import Editorial
from src.entities.Ejemplar import Ejemplar
from src.entities.Libro import Libro
from src.entities.Prestamo import Prestamo
from src.entities.Usuario import Usuario
from src.entities.DetallePrestamo import DetallePrestamo
from src.entities.LibroAutor import LibroAutor
from src.entities.Empleado import Empleado
from src.entities.Multa import Multa
from src.entities.Reserva import Reserva

# 2. Importar los endpoints
from src.endpoints import (
    Autor, usuario, Libro, Ejemplar, Prestamo, 
    DetallePrestamo, LibroAutor, Multa, Reserva, 
    Editorial, Empleado, Categoria
)

# 3. Esta línea crea las tablas en tu archivo biblioteca.db apenas arranca el programa
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Api Biblioteca", version="1.0.0")

# 4. CONFIGURACIÓN DE CORS: Esto es lo que permite que Angular (puerto 4200)
# pueda hablar con FastAPI (puerto 8000) sin errores.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Permite todas las conexiones
    allow_credentials=True,
    allow_methods=["*"], # Permite todos los métodos (GET, POST, etc.)
    allow_headers=["*"], # Permite todos los encabezados
)

# 5. Registro de rutas
app.include_router(Autor.router)
app.include_router(usuario.router)
app.include_router(Libro.router)
app.include_router(Ejemplar.router)
app.include_router(Prestamo.router)
app.include_router(DetallePrestamo.router)
app.include_router(LibroAutor.router)
app.include_router(Multa.router)
app.include_router(Reserva.router)
app.include_router(Editorial.router)
app.include_router(Empleado.router)
app.include_router(Categoria.router)

@app.get("/")
def root():
    return {"message": "Bienvenido a la API de Biblioteca - Sistema Activo"}