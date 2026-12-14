#!/usr/bin/env python3
"""Простой stdio MCP-сервер с инструментом calculate.

Протокол: JSON-RPC 2.0 поверх stdio (по одному JSON-сообщению на строку).
Зависимостей не требует — работает на любом Python 3.8+.

Инструмент принимает два числа (a, b) и операцию:
  сложение:    add | plus | + | сложение
  вычитание:   subtract | minus | - | вычитание
  умножение:   multiply | times | * | × | умножение
  деление:     divide | over | / | ÷ | деление

Деление на ноль возвращает isError (не бросает исключение).
"""
import json
import sys

NAME = "calculate"
VERSION = "1.0.0"


def respond(msg_id, result=None, error=None):
    """Отправляет одно JSON-RPC сообщение в stdout (newline-delimited)."""
    resp = {"jsonrpc": "2.0", "id": msg_id}
    if error is not None:
        resp["error"] = error
    else:
        resp["result"] = result
    sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def tool_error(msg, msg_id=None):
    """Ошибка уровня инструмента: не ломает соединение, возвращается клиенту."""
    return {
        "isError": True,
        "content": [{"type": "text", "text": msg}],
    }


def number(value):
    """Приводит значение к числу. Возвращает (ok, value_or_error)."""
    try:
        return True, float(value)
    except (TypeError, ValueError):
        return False, "a и b должны быть числами"


def format_number(value):
    """Показывает целое без хвостового '.0'."""
    if value == int(value):
        return str(int(value))
    return str(value)


OPERATIONS = {
    "add": ("сложение", lambda a, b: a + b),
    "plus": ("сложение", lambda a, b: a + b),
    "+": ("сложение", lambda a, b: a + b),
    "сложение": ("сложение", lambda a, b: a + b),
    "subtract": ("вычитание", lambda a, b: a - b),
    "minus": ("вычитание", lambda a, b: a - b),
    "-": ("вычитание", lambda a, b: a - b),
    "вычитание": ("вычитание", lambda a, b: a - b),
    "multiply": ("умножение", lambda a, b: a * b),
    "times": ("умножение", lambda a, b: a * b),
    "*": ("умножение", lambda a, b: a * b),
    "×": ("умножение", lambda a, b: a * b),
    "умножение": ("умножение", lambda a, b: a * b),
    "divide": ("деление", lambda a, b: a / b),
    "over": ("деление", lambda a, b: a / b),
    "/": ("деление", lambda a, b: a / b),
    "÷": ("деление", lambda a, b: a / b),
    "деление": ("деление", lambda a, b: a / b),
}

TOOL = {
    "name": "calculate",
    "description": (
        "Выполняет арифметическую операцию над двумя числами a и b. "
        "Операции: сложение, вычитание, умножение, деление. "
        "При делении на ноль возвращается ошибка, а не исключение."
    ),
    "inputSchema": {
        "type": "object",
        "properties": {
            "a": {"type": "number", "description": "Первое число"},
            "b": {"type": "number", "description": "Второе число"},
            "operation": {
                "type": "string",
                "description": (
                    "Операция: add/plus/+/сложение, subtract/-/minus/вычитание, "
                    "multiply/*/times/×/умножение, divide// /over/÷/деление"
                ),
            },
        },
        "required": ["a", "b", "operation"],
        "additionalProperties": False,
    },
}


def handle_tool_call(params):
    name = params.get("name") if isinstance(params, dict) else None
    arguments = params.get("arguments") or {} if isinstance(params, dict) else {}

    if name != "calculate":
        return tool_error(f"Неизвестный инструмент: {name}")

    operation = str(arguments.get("operation", "")).strip().lower() if arguments.get("operation") is not None else ""
    if not operation:
        return tool_error("Укажите operation: сложение, вычитание, умножение или деление")

    ok, a = number(arguments.get("a"))
    if not ok:
        return tool_error(a)
    ok, b = number(arguments.get("b"))
    if not ok:
        return tool_error(b)

    entry = OPERATIONS.get(operation)
    if entry is None:
        return tool_error(f"Неизвестная операция: {operation}")

    label, func = entry
    if label == "деление" and b == 0:
        return tool_error("Деление на ноль невозможно")

    result = func(a, b)
    return {
        "content": [
            {
                "type": "text",
                "text": f"{label}: {format_number(a)} {operation} {format_number(b)} = {format_number(result)}",
            }
        ]
    }


def handle_message(msg):
    if not isinstance(msg, dict):
        return
    msg_id = msg.get("id")
    method = msg.get("method")
    params = msg.get("params") or {}

    if method == "initialize":
        respond(
            msg_id,
            result={
                "protocolVersion": "2025-06-18",
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": NAME, "version": VERSION},
            },
        )
    elif method == "ping":
        respond(msg_id, result={})
    elif method == "tools/list":
        respond(msg_id, result={"tools": [TOOL]})
    elif method == "tools/call":
        respond(msg_id, result=handle_tool_call(params))
    elif method and method.startswith("notifications/"):
        # initialized и прочие уведомления не требуют ответа
        pass
    elif msg_id is not None:
        respond(msg_id, error={"code": -32601, "message": f"Method not found: {method}"})


def main():
    # Читаем newline-delimited JSON-RPC из stdin. Строки Content-Length (если
    # клиент использует LSP-style framing) пропускаем, работаем по строкам.
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        if line.lower().startswith("content-length"):
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        handle_message(msg)


if __name__ == "__main__":
    main()
