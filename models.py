from pydantic import BaseModel, field_validator, EmailStr, ValidationInfo
from typing import List, Literal
from datetime import date, datetime
import re


class AppealRequest(BaseModel):
    """Модель для обращения абонента"""
    surname: str  # Фамилия
    first_name: str  # Имя
    date_of_birth: date  # Дата рождения
    phone: str  # Номер телефона
    email: EmailStr  # E-mail
    reasons: List[Literal["нет доступа к сети", "не работает телефон", "не приходят письма"]]  # Причины обращения
    problem_detected_at: datetime  # Дата и время обнаружения проблемы

    @field_validator('surname', 'first_name')
    @classmethod
    def validate_cyrillic_name(cls, v: str, info: ValidationInfo) -> str:
        """Валидатор для фамилии и имени: проверка кириллицы и заглавной буквы"""
        if not v:
            raise ValueError(f'{info.field_name} не может быть пустым')
        
        # Проверка на кириллицу, начинается с заглавной буквы
        pattern = r'^[А-ЯЁ][а-яё]+$'
        if not re.match(pattern, v):
            raise ValueError(
                f'{info.field_name} должен начинаться с заглавной буквы '
                f'и содержать только кириллические символы'
            )
        return v

    @field_validator('phone')
    @classmethod
    def validate_phone(cls, v: str) -> str:
        """Валидатор для номера телефона: формат +7XXXXXXXXXX"""
        if not v:
            raise ValueError('Номер телефона не может быть пустым')
        
        # Проверка формата +7 и 10 цифр
        pattern = r'^\+7\d{10}$'
        if not re.match(pattern, v):
            raise ValueError(
                'Номер телефона должен быть в формате +7XXXXXXXXXX '
                '(где X - это 10 цифр)'
            )
        return v

    @field_validator('reasons')
    @classmethod
    def validate_reasons(cls, v: List[str]) -> List[str]:
        """Валидатор для причин обращения: проверка на пустой список"""
        if not v or len(v) == 0:
            raise ValueError('Необходимо указать хотя бы одну причину обращения')
        return v

