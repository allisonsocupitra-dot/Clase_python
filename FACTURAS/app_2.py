
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import date
 
app = FastAPI()
 
# ──────────────────────────────────────────
# Listas en memoria (sin base de datos)
# ──────────────────────────────────────────
lista_clientes = []
lista_facturas = []
lista_transacciones = []
 
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", reload=True)
 
 
# ──────────────────────────────────────────
# Modelos
# ──────────────────────────────────────────
class Cliente(BaseModel):
    id: int
    nome: str
    descripcion: Optional[str] = None
 
class Factura(BaseModel):
    id: int
    fecha: date
    valor_total: float
    cliente: int          # id del cliente
 
class Transaccion(BaseModel):
    id: int
    vr_unitario: float
    cantidad: int
    factura_id: int       # id de la factura
 
 
# ──────────────────────────────────────────
# Endpoints CLIENTES
# ──────────────────────────────────────────
@app.get("/clientes")
def get_clientes():
    return {"clientes": lista_clientes}
 
@app.post("/clientes")
def crear_cliente(datos_cliente: Cliente):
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
 
 
# ──────────────────────────────────────────
# Endpoints FACTURAS
# ──────────────────────────────────────────
@app.get("/facturas")
def get_facturas():
    return {"facturas": lista_facturas}
 
@app.post("/facturas")
def crear_factura(datos_factura: Factura):
    lista_facturas.append(datos_factura)
    return {"mensaje": "Se creó la factura"}
 
@app.put("/facturas/{id}")
def editar_factura(id: int, datos_factura: Factura):
    for i, factura in enumerate(lista_facturas):
        if factura.id == id:
            lista_facturas[i] = datos_factura
            return {"mensaje": "Factura actualizada correctamente"}
    raise HTTPException(status_code=404, detail="Factura no encontrada")
 
@app.delete("/facturas/{id}")
def eliminar_factura(id: int):
    for i, factura in enumerate(lista_facturas):
        if factura.id == id:
            lista_facturas.pop(i)
            return {"mensaje": "Factura eliminada correctamente"}
    raise HTTPException(status_code=404, detail="Factura no encontrada")
 
 
# ──────────────────────────────────────────
# Endpoints TRANSACCIONES
# ──────────────────────────────────────────
@app.get("/transacciones")
def get_transacciones():
    return {"transacciones": lista_transacciones}
 
@app.post("/transacciones")
def crear_transaccion(datos_transaccion: Transaccion):
    lista_transacciones.append(datos_transaccion)
    return {"mensaje": "Se creó la transacción"}
 
@app.put("/transacciones/{id}")
def editar_transaccion(id: int, datos_transaccion: Transaccion):
    for i, transaccion in enumerate(lista_transacciones):
        if transaccion.id == id:
            lista_transacciones[i] = datos_transaccion
            return {"mensaje": "Transacción actualizada correctamente"}
    raise HTTPException(status_code=404, detail="Transacción no encontrada")
 
@app.delete("/transacciones/{id}")
def eliminar_transaccion(id: int):
    for i, transaccion in enumerate(lista_transacciones):
        if transaccion.id == id:
            lista_transacciones.pop(i)
            return {"mensaje": "Transacción eliminada correctamente"}
    raise HTTPException(status_code=404, detail="Transacción no encontrada")