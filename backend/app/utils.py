import asyncio
import base64
from fastapi import UploadFile
from langchain.messages import HumanMessage, SystemMessage

from app.features.medical_imaging.schema import instructions


async def create_messages(
    text: str | None = None,
    images: list[UploadFile] | None = None,
):
    """
    Create LangChain Message

    Parameters:
        images (list[UploadFile]): Optional list of images
        text (str | None): Optional text input
    Returns:
        output (HumanMessage): LangChain Message
    """

    content = []
    if not text and not images:
        raise ValueError("At least one input must be provided.")

    if text:
        content.append({"type": "text", "text": text})

    if images:
        tasks = [encode_image(image) for image in images]
        encoded_images = await asyncio.gather(*tasks)

        for encoded_image in encoded_images:
            image_input = {
                "type": "image_url",
                "image_url": f"data:image/jpeg;base64,{encoded_image}",
            }
            content.append(image_input)

    return [
        SystemMessage(instructions),
        HumanMessage(content)
    ]


async def encode_image(image: UploadFile):
    """
    Encode UploadFile image to Base64 string

    Parameters:
        image (UploadFile): Input image in UploadFile format
    Returns:
        output (str): Encoded image in base64 string format
    """
    contents = await image.read()
    encoded_image = base64.b64encode(contents).decode("utf-8")
    return encoded_image
