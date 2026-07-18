import time
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse

app = FastAPI()

# "Base de datos" simulada en memoria
BANNED_IPS = {"192.168.1.99", "10.0.0.5"}
REQUEST_COUNTERS = {}

# 1. MIDDLEWARE DE SEGURIDAD (IP Blacklist)
@app.middleware("http")
async def block_banned_ips(request: Request, call_next):
    client_ip = request.client.host
    if client_ip in BANNED_IPS:
        return JSONResponse(
            status_code=403, 
            content={"detail": "Acceso denegado: Tu IP está en la lista negra."}
        )
    
    # Si todo está bien, continúa a la siguiente etapa
    response = await call_next(request)
    return response


# 2. MIDDLEWARE DE ANALÍTICA (Contador de peticiones)
@app.middleware("http")
async def count_requests(request: Request, call_next):
    client_ip = request.client.host
    
    # Incrementamos el contador para esta IP
    REQUEST_COUNTERS[client_ip] = REQUEST_COUNTERS.get(client_ip, 0) + 1
    
    response = await call_next(request)
    return response


# 3. MIDDLEWARE DE RENDIMIENTO (Métricas de tiempo de respuesta)
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    
    response = await call_next(request)
    
    process_time = time.time() - start_time
    # Añadimos el tiempo de ejecución en las cabeceras de la respuesta
    response.headers["X-Process-Time"] = f"{process_time:.4f} seconds"
    
    return response


# --- RUTAS DE LA API ---

@app.get("/")
async def root():
    return {"message": "Bienvenido a la API segura"}

@app.get("/items")
async def get_items():
    # Simulamos un pequeño retraso para ver el middleware de tiempo en acción
    time.sleep(0.1) 
    return {"items": ["item1", "item2", "item3"]}

@app.get("/stats")
async def get_stats():
    # Ruta para ver cuántas veces ha llamado cada IP a la API
    return {"analytics": REQUEST_COUNTERS}