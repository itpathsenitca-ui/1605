import fastapi, uvicorn
app = fastapi.FastAPI()
@app.post("/auth")
def auth():
    return ""

@app.get("/")
def main_url():
    return ""
@app.get("/logs")
def main_url():
    return ""
if __name__ == "__main__":
    uvicorn.run("main:app",
                port=8000)