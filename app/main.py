from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import text_to_sql
import uvicorn

app = FastAPI(title="Text to SQL GenAI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# include routes
app.include_router(text_to_sql.router)

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8001, reload=True)
