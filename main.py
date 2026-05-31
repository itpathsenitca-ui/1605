# import fastapi, uvicorn
# app = fastapi.FastAPI()
# @app.get("/")
# def main_url():
#     return ""
# if __name__ == "__main__":
#     uvicorn.run("main:app", port = 8000)

import fastapi, uvicorn
from shemas.shemas import Data, Android
from router.router import router
app = fastapi.FastAPI()

app.include_router(router)
if __name__ == "__main__":
 uvicorn.run("main:app", port = 8000)
