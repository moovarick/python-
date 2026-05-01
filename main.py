from fastapi import FastAPI, Path, Query, Body, HTTPException

app = FastAPI()


base_de_datos = [
    {"id": 1, "titulo": "El Señor de los Anillos", "autor": "J.R.R. Tolkien", "precio": 15000},
    {"id": 2, "titulo": "Cien Años de Soledad", "autor": "Gabriel García Márquez", "precio": 12000}
]


@app.get("/libros")
def obtener_todos_los_libros(
    limite: int = Query(10, ge=1, le=50, description="Límite de libros a devolver")
):
    return {"libros": base_de_datos[:limite]}



@app.get("/libros/{id_libro}")
def obtener_libro_por_id(
    id_libro: int = Path(..., ge=1, description="El ID del libro")
):
    for libro in base_de_datos:
        if libro["id"] == id_libro:
            return libro
    
    raise HTTPException(status_code=404, detail="Libro no encontrado")



@app.post("/libros")
def crear_libro(
    id: int = Body(..., ge=1),
    titulo: str = Body(..., min_length=3),
    autor: str = Body(..., min_length=3),
    precio: int = Body(..., ge=0)
):
    
    for libro in base_de_datos:
        if libro["id"] == id:
            raise HTTPException(status_code=400, detail="El ID ya existe en la biblioteca")
    
    nuevo_libro = {"id": id, "titulo": titulo, "autor": autor, "precio": precio}
    base_de_datos.append(nuevo_libro)
    
    return {"mensaje": "Libro creado exitosamente", "libro": nuevo_libro}



@app.put("/libros/{id_libro}")
def actualizar_libro(
    id_libro: int = Path(..., ge=1),
    nuevo_titulo: str = Body(..., min_length=3),
    nuevo_precio: int = Body(..., ge=0)
):
    for libro in base_de_datos:
        if libro["id"] == id_libro:
            libro["titulo"] = nuevo_titulo
            libro["precio"] = nuevo_precio
            return {"mensaje": "Libro actualizado", "libro": libro}
            
    raise HTTPException(status_code=404, detail="Libro no encontrado para actualizar")



@app.delete("/libros/{id_libro}")
def eliminar_libro(
    id_libro: int = Path(..., ge=1)
):
    for libro in base_de_datos:
        if libro["id"] == id_libro:
            base_de_datos.remove(libro)
            return {"mensaje": "Libro eliminado correctamente"}
            
    raise HTTPException(status_code=404, detail="Libro no encontrado para eliminar")