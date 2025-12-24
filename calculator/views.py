import json
from django.shortcuts import render
from django.http import JsonResponse
import ast
import operator

def home(request):
    history = request.session.get("history", [])
    return render(request, "index.html", {"history": history})


allowed_operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv
}

def safe_eval(node):
    if isinstance(node, ast.Num):
        return node.n
    elif isinstance(node, ast.BinOp):
        return allowed_operators[type(node.op)](
            safe_eval(node.left),
            safe_eval(node.right)
        )
    else:
        raise ValueError("Invalid expression")

def calculate(request):
    data = json.loads(request.body)
    expr = data.get("expression", "")

    try:
        tree = ast.parse(expr, mode='eval')
        result = safe_eval(tree.body)
        return JsonResponse({"result": result})
    except:
        return JsonResponse({"error": "Invalid expression"}, status=400)
