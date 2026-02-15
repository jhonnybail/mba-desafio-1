# Ingestão e Busca Semântica com LangChain e PostgreSQL

Sistema de ingestão de documentos PDF e busca semântica via CLI, utilizando LangChain, OpenAI e PostgreSQL com pgVector.

## Pré-requisitos

- Python 3.11+
- Docker e Docker Compose
- Chave de API da OpenAI

## Configuração

1. Crie o arquivo `.env` a partir do template:

```bash
cp .env.example .env
```

2. Edite o `.env` e insira sua chave da OpenAI:

```
OPENAI_API_KEY=sk-sua-chave-aqui
```

3. Crie e ative o ambiente virtual:

```bash
python3 -m venv venv
source venv/bin/activate
```

4. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

### 1. Subir o banco de dados

```bash
docker compose up -d
```

### 2. Executar ingestão do PDF

```bash
python src/ingest.py
```

### 3. Rodar o chat interativo

```bash
python src/chat.py
```

### Busca avulsa (opcional)

```bash
python src/search.py
```

## Arquitetura

O projeto segue Clean Architecture com princípios SOLID:

```
src/
├── domain/           # Interfaces (Ports) e regras de domínio
├── infrastructure/   # Adapters (OpenAI, PGVector, PDF)
├── application/      # Use Cases (Ingestão e Busca)
├── config.py         # Configurações via variáveis de ambiente
├── container.py      # Injeção de Dependência
├── ingest.py         # Entry point: ingestão do PDF
├── search.py         # Entry point: busca avulsa
└── chat.py           # Entry point: chat interativo CLI
```

## Variáveis de Ambiente

| Variável | Padrão | Descrição |
|---|---|---|
| `OPENAI_API_KEY` | (obrigatória) | Chave de API da OpenAI |
| `EMBEDDING_MODEL` | `text-embedding-3-small` | Modelo de embeddings |
| `LLM_MODEL` | `gpt-5-nano` | Modelo de LLM |
| `PG_CONNECTION_STRING` | `postgresql+psycopg://langchain:langchain@localhost:6024/langchain` | Conexão com o PostgreSQL |
| `PDF_PATH` | `Monografia-2.0.pdf` | Caminho do PDF para ingestão |
| `CHUNK_SIZE` | `1000` | Tamanho dos chunks |
| `CHUNK_OVERLAP` | `150` | Overlap entre chunks |
| `SEARCH_K` | `10` | Número de resultados na busca |
