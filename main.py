from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline 

app = FastAPI()

try:
    generator = pipeline("text-generation", model="gpt2")
    print("Модель GPT-2 успешно загружена.")
except Exception as e:
    print(f"Ошибка при загрузке модели GPT-2: {e}")
    generator = None

class TextGenerationRequest(BaseModel):
    text: str

@app.post("/generate-text/")
async def generate_text_endpoint(request: TextGenerationRequest):
    if generator is None:
        return {"error": "Модель не загружена."}, 500
    input_text = request.text
    try:
        result = generator(input_text)
        generated_texts = [item['generated_text'] for item in result]
        return {"input_text": input_text, "generated_texts": generated_texts}
    except Exception as e:
        return {"error": f"Произошла ошибка при генерации текста: {e}"}, 500