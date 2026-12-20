import logging
from fastapi import FastAPI, Form, UploadFile
from typing import Annotated
from langchain_ollama import ChatOllama

from app.config import settings
from app.features.medical_imaging.schema import MedicalImaging
from app.utils import create_messages

app = FastAPI(root_path=settings.API_PREFIX, title=settings.PROJECT_NAME)


@app.get("/")
def read_root():
    return "OK"


@app.post("/medical_imaging")
async def create_medical_imaging(
    images: list[UploadFile] | None = None,
    text: Annotated[str | None, Form()] = None,
):
    try:
        model = ChatOllama(
            model=settings.MEDICAL_IMAGING_MODEL,
            temperature=0,
        )

        model_with_structure = model.with_structured_output(MedicalImaging)

        messages = await create_messages(images=images, text=text)

        result = model_with_structure.invoke(messages)

        return result
    except Exception:
        logging.exception("Failed to create medical imaging")
