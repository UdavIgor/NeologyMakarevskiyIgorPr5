from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from models import AppealRequest
import json
import os
from datetime import datetime
from uuid import uuid4
from pathlib import Path

app = FastAPI(
    title="Сервис обращений абонентов",
    description="API для сбора и сохранения обращений абонентов",
    version="1.0.0"
)

# Директория для сохранения JSON файлов
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)


@app.post("/appeal", response_model=dict)
async def create_appeal(appeal: AppealRequest):
    """
    Эндпойнт для создания обращения абонента.
    
    Принимает данные обращения, валидирует их через Pydantic модель
    и сохраняет в JSON файл.
    """
    try:
        # Генерируем уникальное имя файла
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        unique_id = str(uuid4())[:8]
        filename = f"appeal_{timestamp}_{unique_id}.json"
        filepath = DATA_DIR / filename
        
        # Преобразуем модель в словарь для сохранения
        appeal_dict = appeal.model_dump()
        
        # Преобразуем date и datetime в строки для JSON
        appeal_dict['date_of_birth'] = appeal_dict['date_of_birth'].isoformat()
        appeal_dict['problem_detected_at'] = appeal_dict['problem_detected_at'].isoformat()
        
        # Сохраняем в JSON файл
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(appeal_dict, f, ensure_ascii=False, indent=2)
        
        return {
            "status": "success",
            "message": "Обращение успешно сохранено",
            "filename": filename,
            "filepath": str(filepath),
            "data": appeal_dict
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ошибка при сохранении обращения: {str(e)}"
        )


@app.get("/")
async def root():
    """Корневой эндпойнт с информацией о сервисе"""
    return {
        "service": "Сервис обращений абонентов",
        "version": "1.0.0",
        "endpoints": {
            "POST /appeal": "Создать новое обращение",
            "GET /docs": "Документация API (Swagger UI)"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

