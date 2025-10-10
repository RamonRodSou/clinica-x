from fastapi import FastAPI
from controllers import pdf_controller

app = FastAPI(title="PDF para JSON", version="1.0.0")
app.include_router(pdf_controller.router)
