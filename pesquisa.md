# 📚 Pesquisa de Atualização — CORS

## Fontes consultadas
- [Documentação Oficial do FastAPI — CORS](https://fastapi.tiangolo.com/tutorial/cors/)
- [Release Notes do FastAPI](https://fastapi.tiangolo.com/release-notes/)
- [Código-fonte oficial do Starlette — cors.py](https://raw.githubusercontent.com/encode/starlette/master/starlette/middleware/cors.py)
- [MDN Web Docs — CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS)

---

## Versões e Requisitos
- **FastAPI no PyPI (atual):** `0.165.1` (lançada em 03/12/2026).
- **Instalada no projeto:** `0.141.1`.
- **Requisito de Python:** Python >= 3.11 nas versões mais recentes.
- **Dependências diretas de CORS:** O FastAPI não implementa o CORS do zero; ele reexporta o `CORSMiddleware` da biblioteca `starlette` (`starlette.middleware.cors.CORSMiddleware`).

---

## O que mudou recentemente no CORSMiddleware
- **Nenhuma mudança estrutural no CORS:** A implementação e os parâmetros continuam os mesmos entre a `0.141.1` e a versão atual.
- **Atenção para futuras atualizações do FastAPI:** Antes de atualizar pacotes em produção, fixe as versões com `pip freeze > requirements.txt` e teste em uma branch separada devido a mudanças de validação em formulários e JSON.

---

## Trecho literal da Documentação Oficial
> *"None of `allow_origins`, `allow_methods` and `allow_headers` can be set to `['*']` if `allow_credentials` is set to `True`. All of them must be explicitly specified."*
> 
> — Documentação Oficial do FastAPI (seção *Use CORSMiddleware*)

---

## Parâmetros e Padrões do CORSMiddleware
- `allow_origins`: Lista de origens permitidas (ex: `["http://localhost:5500"]`). Padrão: `()` (nenhuma).
- `allow_methods`: Métodos HTTP permitidos. Padrão: `["GET"]`. Aceita `["*"]` para todos os métodos padrão.
- `allow_headers`: Cabeçalhos HTTP aceitos. Padrão: `[]`. `Accept`, `Accept-Language`, `Content-Language` e `Content-Type` são safelisted (sempre permitidos).
- `allow_credentials`: Booleano (padrão: `False`). Permite envio de cookies e `Authorization`.
- `allow_private_network`: Booleano (padrão: `False`). Trata requisições de rede pública para rede privada.
- `max_age`: Tempo em cache da resposta de preflight em segundos (padrão: `600`).

---

## Esclarecimento das Dúvidas e Funcionamento Interno

### 1. Por que o exemplo da doc usa `["*"]` com `allow_credentials=True` se o texto proíbe?
A especificação do navegador proíbe estritamente `Access-Control-Allow-Origin: *` quando há credenciais. 
No código-fonte real do Starlette (`starlette/middleware/cors.py`), verificamos que:
- Se você passar `allow_all_headers = True` (`["*"]`), o middleware captura dinamicamente o `Access-Control-Request-Headers` enviado pelo navegador e o reflete de volta no preflight.
- Se você passar `allow_methods = ["*"]`, ele expande para a tupla `ALL_METHODS` (`DELETE`, `GET`, `HEAD`, `OPTIONS`, `PATCH`, `POST`, `PUT`, `QUERY`).
- Se `allow_all_origins = True` e `allow_credentials = True`, o Starlette reflete o `Origin` da requisição em vez de enviar o asterisco literal.
Portanto, a doc oficial é conservadora no texto por segurança, enquanto a implementação do Starlette contorna a limitação nos headers e métodos. Para produção, a boa prática profissional é declarar origens de forma explícita.

### 2. Por que o preview do VS Code não bloqueou e o Chrome bloqueou?
O CORS é uma restrição imposta pelo **navegador web** para proteger dados de um site contra scripts de outro site. O Chrome e o Edge seguem estritamente a política de mesma origem (Same-Origin Policy). Ambientes embutidos (como Electron ou webviews internas) frequentemente relaxam essas verificações ou operam sob privilégios locais.

---

## Definição de Origem
Uma origem é a combinação exata de:
1. **Protocolo** (`http` vs `https`)
2. **Host / Domínio** (`localhost` vs `127.0.0.1` vs `meusite.com`)
3. **Porta** (`5500` vs `8000`)

Se qualquer um desses três elementos for diferente, a chamada é considerada **cross-origin** e dependerá da liberação explícita pelo backend.