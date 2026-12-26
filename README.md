# Pipeline de cotação do dólar (API SGS do Banco Central)

Pipeline de dados em Python que consome a API pública do Banco Central do Brasil (SGS), limpa e valida os dados com pandas, grava em PostgreSQL (Docker) de forma idempotente e roda de forma agendada. O código é separado em módulos com responsabilidade única e coberto por testes com pytest.

> **Status:** em desenvolvimento. Ambiente Docker e conexão com o banco concluídos; próximas etapas: extract, transform, load, agendamento e testes.

## Stack

- Python 3
- `requests` (consumo da API)
- `pandas` (limpeza e validação)
- PostgreSQL 18 (Docker Compose)
- `psycopg` 3 (driver do PostgreSQL)
- `python-dotenv` (variáveis de ambiente)
- `pytest` (testes)

## Estrutura do projeto

```
.
├── src/
│   ├── extract.py     # só chama a API
│   ├── transform.py   # só limpa e valida
│   ├── load.py        # só grava no banco
│   └── main.py        # orquestra as etapas
├── tests/
├── docker-compose.yml
├── .env.example
├── requirements.txt
└── README.md
```

## Como rodar (Windows / PowerShell)

1. Clone o repositório e entre na pasta:

   ```powershell
   git clone <URL-DO-REPOSITORIO>
   cd <PASTA-DO-PROJETO>
   ```

2. Crie e ative o ambiente virtual, e instale as dependências:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Crie o arquivo `.env` a partir do exemplo e preencha os valores:

   ```powershell
   Copy-Item .env.example .env
   ```

   O `.env` **não** vai para o Git. As variáveis são `DB_USER`, `DB_PASSWORD`, `DB_NAME` e `DATABASE_URL` (montada a partir das três primeiras).

   > **Atenção com a senha:** caracteres como `#`, `@`, `:`, `/` e `%` têm significado dentro de uma URL e quebram a `DATABASE_URL`. Use uma senha sem esses caracteres ou aplique percent-encoding.

4. Suba o banco (o Docker Desktop precisa estar aberto):

   ```powershell
   docker compose up -d
   docker compose ps
   ```

5. Teste a conexão com o banco:

   ```powershell
   python src\load.py
   ```

Para parar o banco: `docker compose stop`. Para apagar o banco **e os dados**: `docker compose down -v`.

## Decisões técnicas

- **Fonte dos dados:** API SGS do Banco Central, série diária de dólar. Série utilizada: **Taxa de câmbio - Livre - Dólar americano (venda) - diário | Série 1 | PTAX**.
- **`requests` direto, sem `python-bcb`:** a biblioteca `python-bcb` existe, mas não foi usada porque quero aprender a criar do zero.
- **Limite da API:** em séries diárias, a janela de consulta é de no máximo 10 anos. Acima disso a API responde HTTP 406. A carga histórica precisa ser feita em janelas.
- **Imagem do PostgreSQL:** versão fixada (nunca `latest`). Versão 18.7 para fixar a versão atual, mas que não é a `latest`, que atualiza automaticamente para versões maiores e pode travar o projeto.
- **Volume do PostgreSQL 18:** o volume aponta para `/var/lib/postgresql` (e não `/var/lib/postgresql/data`, caminho das versões 17 e anteriores).
- **Credenciais:** ficam no `.env` (fora do Git). O `.env.example` documenta as variáveis necessárias. O Compose usa a sintaxe `:?` para falhar de forma visível quando uma variável falta.
- **Erros de conexão:** o script sinaliza falha ao sistema operacional (código de saída diferente de zero), para que um agendador perceba que a execução falhou.

## Etapas

- [x] 1. Ambiente (Docker Compose, PostgreSQL, conexão com `psycopg`)
- [ ] 2. Extract (`requests`, timeout, tratamento de status, retry)
- [ ] 3. Transform (limpeza com pandas e log do que foi corrigido)
- [ ] 4. Load (gravação idempotente com `UPSERT` / `ON CONFLICT`)
- [ ] 5. Agendamento
- [ ] 6. Testes (transform primeiro, depois mock da API)
- [ ] 7. Documentação final

## Sobre o desenvolvimento

Projeto desenvolvido por mim, com o Claude como mentor para orientar o estudo e revisar o que escrevi. O código é meu.

### Observações:
- Mensagem: 
   - feat: novos desenvolvimentos
   - chore: para manutenção
   - refactor: para reorganizar código
   - docs: para documentação
      - Exemplo do estilo: docs: preencher decisões técnicas no README.
