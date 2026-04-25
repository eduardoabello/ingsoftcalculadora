from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Calculadora API", version="1.0.0")

# Permitir requests desde el frontend (cualquier origen en desarrollo)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)


class Expresion(BaseModel):
    expresion: str  # Recibe el string desde el frontend, ej: "3+5"


class Resultado(BaseModel):
    resultado: float
    expresion: str


def sumar(expresion: str) -> float:
    """
    Recibe un string con una expresión de suma, ej: '3+5' o '10 + 20 + 5'
    Devuelve la suma de todos los números.
    """
    # Limpiar espacios y dividir por el operador '+'
    partes = expresion.replace(" ", "").split("+")

    if len(partes) < 2:
        raise ValueError(f"La expresión '{expresion}' no contiene un operador '+'")

    numeros = []
    for parte in partes:
        if parte == "":
            raise ValueError("La expresión contiene un '+' sin número")
        numeros.append(float(parte))

    return sum(numeros)


@app.post("/sumar", response_model=Resultado)
def endpoint_sumar(body: Expresion):
    """
    Endpoint que recibe { "expresion": "3+5" }
    y devuelve    { "resultado": 8.0, "expresion": "3+5" }
    """
    try:
        resultado = sumar(body.expresion)
        return Resultado(resultado=resultado, expresion=body.expresion)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        raise HTTPException(status_code=400, detail="Expresión inválida")


@app.get("/health")
def health():
    return {"status": "ok"}
