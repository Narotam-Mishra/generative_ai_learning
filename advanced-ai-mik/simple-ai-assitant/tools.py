"""Functions and OpenAI-compatible schemas exposed to the assistant."""

import ast
import operator
import os
import re
import json
import requests
from datetime import datetime

from dotenv import load_dotenv
from utilities.utilities import log
from rag import search

load_dotenv(override=True)

def search_knowledge_base(query):
    results = search(query, top_k=2)

    log(f"📚 Knowledge base search: {query}")
    for r in results:
        log(f"   {r['score']:.2f} - {r['source']} #{r['chunk_id']}")
    
    blocks = []
    for r in results:
        sourceFileName = r['source']
        chunkId = r['chunk_id']
        chunkText = r['text']

        header = f"[{sourceFileName} #{chunkId}]"
        block = f"{header}\n{chunkText}"
        blocks.append(block)

    return "\n\n".join(blocks)

def get_user_city():
    return "Bangalore"

def get_current_time():
    """Return the current local date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_city_weather(city):
    """Fetch current conditions for a city from WeatherAPI."""
    api_key = os.getenv("WEATHER_API_KEY")
    if not api_key:
        return "Weather is unavailable: WEATHER_API_KEY is not configured."

    try:
        response = requests.get(
            "https://api.weatherapi.com/v1/current.json",
            params={"q": city, "key": api_key},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
        location = data["location"]["name"]
        current = data["current"]
        return (
            f"{location}: {current['temp_c']}°C ({current['condition']['text']}), "
            f"feels like {current['feelslike_c']}°C, humidity {current['humidity']}%."
        )
    except requests.RequestException as exc:
        return f"Could not fetch weather for {city}: {exc}"
    except (KeyError, ValueError):
        return f"Could not read the weather response for {city}. Check the city name and API key."


_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY_OPERATORS = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _evaluate_math_node(node):
    """Evaluate only numeric literals and basic arithmetic; never execute code."""
    if isinstance(node, ast.Expression):
        return _evaluate_math_node(node.body)
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        left = _evaluate_math_node(node.left)
        right = _evaluate_math_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponent is too large")
        return _BINARY_OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        return _UNARY_OPERATORS[type(node.op)](_evaluate_math_node(node.operand))
    raise ValueError("Use numbers and basic operators only")


def calculate(expression):
    """Safely calculate an arithmetic expression (supports +, -, *, /, //, %, **)."""
    if len(expression) > 200:
        return "Could not calculate: expression is too long."
    try:
        result = _evaluate_math_node(ast.parse(expression, mode="eval"))
        if isinstance(result, float) and not (float("-inf") < result < float("inf")):
            return "Could not calculate: result is not finite."
        return result
    except (SyntaxError, ValueError, TypeError, ZeroDivisionError, OverflowError) as exc:
        return f"Could not calculate: {exc}"


def convert_temperature(value, from_unit, to_unit):
    """Convert a temperature between Celsius, Fahrenheit, and Kelvin."""
    units = {"c": "celsius", "celsius": "celsius", "f": "fahrenheit", "fahrenheit": "fahrenheit", "k": "kelvin", "kelvin": "kelvin"}
    source = units.get(from_unit.strip().lower())
    target = units.get(to_unit.strip().lower())
    if not source or not target:
        return "Use celsius (C), fahrenheit (F), or kelvin (K) for both units."

    celsius = value if source == "celsius" else (value - 32) * 5 / 9 if source == "fahrenheit" else value - 273.15
    if celsius < -273.15:
        return "Temperature cannot be below absolute zero (-273.15°C)."
    converted = celsius if target == "celsius" else celsius * 9 / 5 + 32 if target == "fahrenheit" else celsius + 273.15
    symbols = {"celsius": "°C", "fahrenheit": "°F", "kelvin": "K"}
    return f"{value:g}{symbols[source]} = {converted:.2f}{symbols[target]}"


def get_text_statistics(text):
    """Return character, word, and sentence counts for text."""
    words = re.findall(r"\b[\w'-]+\b", text, flags=re.UNICODE)
    sentences = len(re.findall(r"[^.!?]+[.!?]+|[^.!?]+$", text.strip())) if text.strip() else 0
    return {"characters": len(text), "characters_without_spaces": sum(not char.isspace() for char in text), "words": len(words), "sentences": sentences}


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Returns the current local date and time.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_city_weather",
            "description": "Returns current weather conditions for a city.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string", "description": "City to get the weather for"}},
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Safely evaluate a basic arithmetic expression, such as (12 + 8) * 3 / 2.",
            "parameters": {
                "type": "object",
                "properties": {"expression": {"type": "string", "description": "Arithmetic expression using numbers and +, -, *, /, //, %, or **"}},
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "convert_temperature",
            "description": "Convert a temperature between Celsius, Fahrenheit, and Kelvin.",
            "parameters": {
                "type": "object",
                "properties": {
                    "value": {"type": "number", "description": "Temperature value"},
                    "from_unit": {"type": "string", "enum": ["celsius", "fahrenheit", "kelvin", "C", "F", "K"]},
                    "to_unit": {"type": "string", "enum": ["celsius", "fahrenheit", "kelvin", "C", "F", "K"]},
                },
                "required": ["value", "from_unit", "to_unit"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_text_statistics",
            "description": "Count characters, non-space characters, words, and sentences in text.",
            "parameters": {
                "type": "object",
                "properties": {"text": {"type": "string", "description": "Text to analyze"}},
                "required": ["text"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_user_city",
            "description": "Returns the city where the user lives. Use this when user says 'my city', 'where I live' or 'my location' without naming the city.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_knowledge_base",
            "description" : "Searches the ABC Technologies company knowledge base: leave, medical, HR, hiring, tech, incident "
                            "reports and travel expense policies. Use it for any question about company policies or documents. "
                            "Returns the most relevant passages with their source.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The user's question, rewritten as a short, self-contained search query.",
                    }
                },
                "required": ["query"],
            },
        },
    },
]

FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time": get_current_time,
    "get_city_weather": get_city_weather,
    "search_knowledge_base" : search_knowledge_base,
    "calculate": calculate,
    "convert_temperature": convert_temperature,
    "get_text_statistics": get_text_statistics,
    "get_user_city": get_user_city,
}

def run_tool(tool_call):
    func_name = tool_call.function.name
    func_args = {}
    
    try:
        func_args = json.loads(tool_call.function.arguments or "{}")
        log(f"🔧 {func_name}({func_args})")
        fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
        result = fn(**func_args)
    
    except Exception as e:
        result = f"Error while running {func_name} : {e}"
    
    log(f"   → {result}")
    return str(result)