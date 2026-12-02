from fastapi import FastAPI, HTTPException, Path, Request
from fastapi.responses import JSONResponse
from mysql.connector import Error as MySQLError

from database import executar_sql

app = FastAPI(title="API da pet-school")


@app.exception_handler(MySQLError)
def erro_de_banco(request: Request, exc: MySQLError):
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc)},
    )


def representar_pet(pet):
    return {
        "id": pet["id"],
        "nome": pet["nome"],
        "especie": pet["especie"],
        "raca": pet["raca"],
        "tutor_id": pet["tutor_id"],
    }


def representar_tutor(tutor):
    return {
        "id": tutor["id"],
        "nome": tutor["nome"],
        "telefone": tutor["telefone"],
        "email": tutor["email"],
    }


@app.get("/pets")
def listar_pets():
    sql = "SELECT id, nome, especie, raca, tutor_id FROM pets"
    pets = executar_sql(sql)

    return [representar_pet(pet) for pet in pets]


@app.get("/tutores")
def listar_tutores():
    sql = "SELECT id, nome, telefone, email FROM tutores"
    tutores = executar_sql(sql)

    return [representar_tutor(tutor) for tutor in tutores]


@app.get("/pets/{pet_id}")
def consultar_pet(pet_id: int = Path(gt=0)):
    sql = "SELECT id, nome, especie, raca, tutor_id FROM pets WHERE id = %s"
    parametros = (pet_id,)
    pets = executar_sql(sql, parametros)

    if not pets:
        raise HTTPException(status_code=404, detail="Pet não encontrado")

    return representar_pet(pets[0])


@app.get("/tutores/{tutor_id}")
def consultar_tutor(tutor_id: int = Path(gt=0)):
    sql = "SELECT id, nome, telefone, email FROM tutores WHERE id = %s"
    parametros = (tutor_id,)
    tutores = executar_sql(sql, parametros)

    if not tutores:
        raise HTTPException(status_code=404, detail="Tutor não encontrado")

    return representar_tutor(tutores[0])