from fastapi import FastAPI
import uvicorn
from routers.tasks import router as tasks_router

app = FastAPI(title="Task Manager API", version="1.0.0")

# Include the tasks router
app.include_router(tasks_router)


@app.get("/")
async def root():
    return {"message": "Welcome to Task Manager API"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)