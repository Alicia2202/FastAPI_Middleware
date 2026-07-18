import time
import time
from fastapi import Request, Response
from fastapi.responses import JSONResponse

# "Base de datos" simulada en memoria
BANNED_IPS = {"192.168.1.99", "10.0.0.5", "127.0.0.2"}
REQUEST_COUNTERS = {}

async def block_banned_ips(request: Request, call_next):
    client_ip = request.client.host
    if client_ip in BANNED_IPS:
        return JSONResponse(
            status_code=403, 
            content={"detail": "Acceso denegado: Tu IP está en la lista negra."}
        )
    return await call_next(request)

async def count_requests(request: Request, call_next):
    client_ip = request.client.host
    REQUEST_COUNTERS[client_ip] = REQUEST_COUNTERS.get(client_ip, 0) + 1
    return await call_next(request)

async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = f"{process_time:.4f} seconds"
    return response
