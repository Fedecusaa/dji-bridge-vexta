from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/dji/event")
async def dji_event(request: Request):
    data = await request.json()
    print(data)
    return {"received": True}
