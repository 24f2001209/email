import time
import uuid
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 1. Strict CORS configuration
# No wildcards (*). Only the specified origin is allowed.
ALLOWED_ORIGIN = "https://dash-yqx1v8.example.com"

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_credentials=False,
    allow_methods=["GET", "OPTIONS"], 
    allow_headers=["*"],
)

# 2. Custom Middleware for required headers
@app.middleware("http")
async def add_process_time_and_id_header(request: Request, call_next):
    start_time = time.time()
    request_id = str(uuid.uuid4())
    
    # Process the request
    response = await call_next(request)
    
    # Calculate process time and enforce non-negative decimal
    process_time = time.time() - start_time
    
    # Inject required headers
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = str(max(0.0, process_time))
    
    return response

# 3. Stats Endpoint
@app.get("/stats")
def get_stats(values: str):
    # Parse comma-separated integers
    nums = [int(v.strip()) for v in values.split(",") if v.strip()]
    
    if not nums:
        return {"error": "No valid integers provided."}
    
    n = len(nums)
    s = sum(nums)
    
    # Return JSON exactly as requested
    return {
        "email": "your-logged-in-email@example.com",  # IMPORTANT: Update this line
        "count": n,
        "sum": s,
        "min": min(nums),
        "max": max(nums),
        "mean": s / n
    }