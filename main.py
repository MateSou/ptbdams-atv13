from fastapi import FastAPI, HTTPException
import database


app = FastAPI()

@app.get("/validar/{token_qrcode}")
async def validar_iot(token_qrcode):
    code = database.validate_token(token_qrcode)
    if code == 409:
       return {
            "status": "Falha",
            "mensagem": f"Planta com a chave {token_qrcode} já está validada",
            "codigo": 409
        }
    if code == 204:
        return {
            "status": "Sucesso",
            "mensagem": f"Planta com a chave {token_qrcode} foi validada!",
            "codigo": 204
        }

    if code == 404:
        raise HTTPException(
            status_code=404,
            detail="O Token não existe"
        )
    
    if code == 500:
        raise HTTPException(
            status_code=500,
            detail="Houve algum Erro."
        )
    
    return {"status": "sucesso", "code": code}
