from fastapi import FastAPI, Query

app = FastAPI()

@app.get("/hello")
def hello(name: str = Query(..., description="The name to greet")):
    return {"message": f"Hello {name}"}

@app.get("/health")
def health():
    return {"status": "healthy"}

