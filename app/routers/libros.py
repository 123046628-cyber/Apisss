from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="templates")

# Simulación de base de datos
libros = [
    {
        "id": 1,
        "titulo": "Cien años de soledad",
        "autor": "Gabriel García Márquez",
        "editorial": "Sudamericana",
        "anio": 1967,
        "isbn": "978-8439721593",
        "descripcion": "Una de las obras más importantes de la literatura latinoamericana."
    },
    {
        "id": 2,
        "titulo": "El principito",
        "autor": "Antoine de Saint-Exupéry",
        "editorial": "Reynal & Hitchcock",
        "anio": 1943,
        "isbn": "978-0156012195",
        "descripcion": "Una historia poética sobre la amistad y la vida."
    },
    {
        "id": 3,
        "titulo": "1984",
        "autor": "George Orwell",
        "editorial": "Secker & Warburg",
        "anio": 1949,
        "isbn": "978-0451524935",
        "descripcion": "Una novela distópica que retrata una sociedad controlada por la vigilancia extrema y la manipulación."
    }
]


@router.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        "home.html",
        {"request": request, "libros": libros}
    )

@router.get("/buscar")
def buscar_libro(request: Request, q: str):
    resultado = [
        libro for libro in libros
        if q.lower() in libro["titulo"].lower()
        or q.lower() in libro["autor"].lower()
    ]

    return templates.TemplateResponse(
        "home.html",
        {"request": request, "libros": resultado}
    )

@router.get("/libro/{libro_id}")
def detalle_libro(request: Request, libro_id: int):
    libro = next((l for l in libros if l["id"] == libro_id), None)

    if not libro:
        return {"error": "Libro no encontrado"}

    return templates.TemplateResponse(
        "detalle_libro.html",
        {"request": request, "libro": libro}
    )
