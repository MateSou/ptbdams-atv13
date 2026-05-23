# Documentation

#### **1. Descrição Funcional**
**Objetivo:** Validar aparelhos IoT (Internet of Things) comprado por clientes e registrar seu cadastro.

**Responsabilidades:** 
- Verificar se o ID único do IoT existe;
-  Verificar se ele já está ativo;
- Validar o IoT caso ele exista e não esteja ativo;

### **2. Endpoints da API**
**Método HTTP:** GET

**URL:** localhost:8000/validar

**Descrição da Operação**: É feita uma requisição GET, com o token UUID do aparelho junto. 
A API recebe essa requisição e requisita ao Banco de Dados se existe aquele UUID e se ele já está ativado. 
-  Se existir e Estiver Ativo: Retorna **HTTP 409**, informando que o aparelho já foi ativado.
-  Se existir e Não estiver Ativo: É gravado no Banco de Dados o novo estado do dispositivo e retornado **HTTP 200**, informando que a operação foi um sucesso.
-  Se Não existir o Token: Se o Token não existir, é retornado **HTTP 404**, informando que o Token não foi encontrado.

### **3. Exemplo de Requisição e Resposta**

**Requisição:** [localhost:8000/validar/exemplotoken](http://127.0.0.1:8000/validar/exemplotoken)

**Resposta:**
<img width="1129" height="738" alt="Screenshot from 2026-05-23 13-40-26" src="https://github.com/user-attachments/assets/495bf6fd-0c5f-485d-9b7f-398a129d647c" />


JSON: { "detail": "O Token não existe" }

### **4. Dependências Externas**
A API possui uma conexão com um Banco de Dados (Postgresql), que guarda os UUID dos aparelhos IoT.

### **5. Responsável pelo Serviço:**
Equipe AIC do Projeto de Extensão da faculdade de ADS do Instituto Federal de São Paulo - campus Pirituba.

### **6. Procedimentos Básicos de Operação**
-  **Executar Localmente:**
	Requisitos: Docker instalado no computador e um Banco de Dados PostgreSQL.
	
	Clone o Repositório: 
		`git clone`
	
	Rode este comando dentro do mesmo diretório em que está o arquivo Dockerfile clonado deste repositório: 
		`docker build -t qr-code`
	
	Rode o comando no mesmo diretório em que está o arquivo docker-compose.yml:
		`docker compose up -d`
	
	As credenciais do Banco de Dados devem ser salvas e escritas numa variável de ambiente; 

- **Verificar Logs:**
	Verifique se o container está funcionando:
		`docker compose ps`
	aparecerá algo assim:
	<img width="751" height="50" alt="Screenshot from 2026-05-23 14-14-11" src="https://github.com/user-attachments/assets/f47de65d-9c04-4028-a1b1-8b4f5fe817b3" />


	Rode o comando:
		`docker compose logs [nome-do-service]`
	para verificar os logs gerados pela API. 

	Acesse no seu navegador: localhost:8000/docs para testar se a API está funcionando conforme o esperado. 

	Para reiniciar o serviço, rode os seguintes comandos:
		`docker compose down`
		`docker compose up -d`

### **7. Regras de Negócio**
**Validações:**
-  Checar se o IoT existe
-  Verificar se o mesmo se encontra já ativado

**Comportamento do Serviço:**
O serviço deve retornar cada requisição com seu respectivo resultado, sucesso ou fracasso, informando o motivo. 
O serviço deve ser capaz de conseguir modificar o estado do IoT no Banco de Dados. 

### **9. Métricas Monitoradas**
O consumo do container que contém o Serviço é verificado por uma ferramenta nativa do próprio Docker, também podendo ser feito por outras ferramentas mais especializadas. 
`docker stats` mostra o consumo de CPU e Memória pelo container. 

<img width="764" height="119" alt="Screenshot from 2026-05-23 14-38-40" src="https://github.com/user-attachments/assets/c54389ea-e40e-4ff5-b209-c01a41430f1a" />

