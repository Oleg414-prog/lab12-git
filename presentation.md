---
marp: true
theme: uncover
paginate: true
---

# Лабораторная работа №11  
## Калькулятор на Django

Студент: Сохин О.П и Копылов Г.Н  
Группа: ИСТ-51  

---

## Цель работы

Разработка веб-приложения с использованием Django и контейнеризация с помощью Docker.

---

## Структура проекта

- config — настройки проекта  
- calculator — основное приложение  
- templates — HTML-шаблоны  
- Dockerfile — контейнеризация  

---

## Работа приложения

![alt text](image.png)

---

## Проект в Docker

![alt text](image-1.png)

---

## Модель данных

```python
class CalculationHistory(models.Model):
    num1 = models.FloatField()
    num2 = models.FloatField()
    operation = models.CharField(max_length=1)
    result = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)