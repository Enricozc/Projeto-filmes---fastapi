from fastapi import FastAPI
import funcao

#Rodar o fastapi:
# python -m uvicorn api:app --reload

#Testar api FastAPI
# /docs > documentaçao awagger
# /reduc > documentação reduc 



#Iniciar o fastapi
app = FastAPI(title="Gerenciador de fimes")

@app.get("/")
def home():
    return{"mensagem": "Quero café prof"}

@app.post("/filmes")
def criar_filmes(titulo:str, genero: str, ano: int, avaliaco: float):
    funcao.inserir_filme(titulo, genero, ano, avaliaco)
    return{"mensagem": "Filme adicionado com sucesso!"}

@app.get("/filmes")
def exibir_filmes():
    filmes = funcao.lista_filme()
    lista = []
    for linha in filmes:
        lista.append({ "id": linha[0], 
                      "titulo": linha[1],
                       "genero": linha[2], 
                       "ano": linha[3],
                       "avaliação": linha[4]
                       })
        return{"filmes": lista}