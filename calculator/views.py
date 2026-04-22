from django.shortcuts import render
from .models import CalculationHistory

def index(request):
    result = None

    if request.method == "POST":
        num1 = float(request.POST.get("num1"))
        num2 = float(request.POST.get("num2"))
        operation = request.POST.get("operation")

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            result = num1 / num2 if num2 != 0 else "Ошибка"

        CalculationHistory.objects.create(
            num1=num1,
            num2=num2,
            operation=operation,
            result=result if isinstance(result, float) else 0
        )

    history = CalculationHistory.objects.all().order_by('-created_at')

    return render(request, "calculator/index.html", {
        "result": result,
        "history": history
    })