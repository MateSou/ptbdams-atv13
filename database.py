import os
import psycopg

def conectar_postgres():
    try:
        print("Conectando ao banco....")
        # Conectando ao servidor (Azure, Local ou Docker)
        db = psycopg.connect(
            host=os.getenv("DB_HOST"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASS"),
            port="5432",
            conninfo="connect_timeout=5"
        )
        print("Conseguiu")
        return db
    except Exception as error:
        print("\n" + "="*30)
        print(f"ERRO DE CONEXÃO: {error}")
        print("="*30 + "\n")
        raise error
        

def validate_token(token):
    db_conn = conectar_postgres()
    if db_conn is None:
        raise Exception("A CONEXAO FALHOU! Verifique se o host/senha no .env estao corretos.")
    cursor = db_conn.cursor()
    try:
        print("Token: %s", token)
        sql = "SELECT 1 FROM dispositivos_iot WHERE esp_token = %s"
        cursor.execute(sql, (token,))
        exists = cursor.fetchone()
        if exists:
            #Verifica se já está ativo
            sql_already_active = "SELECT 1 FROM dispositivos_iot WHERE ativo = True AND esp_token = %s"
            cursor.execute(sql_already_active, (token,))
            already_active = cursor.fetchone()
            if already_active:
                return 409
            
            sql_update_status = "UPDATE dispositivos_iot SET ativo = True WHERE esp_token = %s"
            cursor.execute(sql_update_status, (token,))
            db_conn.commit() 
            if cursor.rowcount > 0:
                return 204
            
            #Deu algum erro
            return 500
        return 404
    finally:
        cursor.close()
        db_conn.close()