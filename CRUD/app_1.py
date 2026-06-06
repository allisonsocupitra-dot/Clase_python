from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


lista_clientes = []

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", reload=True)

class Cliente(BaseModel):
    id: int
    nome: str
    descripcion: None=None 

@app.get("/clientes")
def get_clientes():
    return {"clientes": lista_clientes}

@app.post("/clientes")
def crear_clientes(datos_cliente: Cliente):
    lista_clientes.append(datos_cliente)
    return {"mensaje": "Se creó el cliente"}

@app.put("/clientes/{id}")
def editar_cliente(id: int, datos_cliente: Cliente):
    for i, cliente in enumerate(lista_clientes):
        if cliente.id == id:
            lista_clientes[i] = datos_cliente
            return {"mensaje": "Cliente actualizado correctamente"}
    raise HTTPException(status_code=404, detail="Cliente no encontrado")

@app.delete("/clientes/{id}")
def eliminar_cliente(id: int):
    for i, cliente in enumerate(lista_clientes):
        if cliente.id == id:
            lista_clientes.pop(i)
            return {"mensaje": "Cliente eliminado correctamente"}
    raise HTTPException(status_code=404, detail="Cliente no encontrado")