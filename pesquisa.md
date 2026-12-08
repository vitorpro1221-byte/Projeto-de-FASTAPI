📚 Pesquisa de Atualização — CORS

• Fonte consultada:
	• https://fastapi.tiangolo.com/tutorial/cors/ (doc oficial FastAPI)
	• https://fastapi.tiangolo.com/release-notes/ (notas de lançamento verificadas)
	• https://pypi.org/project/fastapi/ (versão atual e metadados)
	• https://raw.githubusercontent.com/encode/starlette/master/docs/middleware.md (doc oficial do Starlette)
• Versão atual e requisitos:
	• FastAPI no PyPI: 0.165.1 (lançada em 03/12/2026).
	• Instalada no meu projeto: 0.141.1.
	• Requisitos de ambiente na versão atual (0.165.1): Exige Python >= 3.11 (o suporte ao Python 3.10 foi removido na versão 0.162.6).
	• Dependências internas relevantes: starlette >= 1.7.0, pydantic >= 2.14.3 e python-multipart >= 0.0.34 (pacotes externos como sqlmodel e uvicorn não estão fixados diretamente no topo do PyPI do FastAPI, mas uvicorn[standard] vem no extra fastapi[standard]).
• O que mudou recentemente (entre 0.141.1 e 0.165.1):
	• Nenhuma mudança no CORSMiddleware: As regras de CORS permanecem idênticas nas documentações do FastAPI e do Starlette (origens explícitas, métodos e headers restritivos por padrão).
	• Principais novidades e Breaking Changes no intervalo (caso atualize):
		• 0.165.0 / 0.164.0: Adicionados limites configuráveis para tamanho do corpo da requisição (request body size limits) e parsing de formulários.
		• 0.163.0: Adicionado limite de concorrência em dependências (Depends(max_concurrency=...)).
		• 0.162.6 (Breaking): Fim do suporte ao Python 3.10.
		• 0.162.0 (Breaking): Campos booleanos omitidos em formulários não assumem mais False automaticamente (voltam a usar o valor padrão declarado ou geram erro de campo ausente).
		• 0.160.0 (Breaking): Configuração extra (ex: extra="forbid") em modelos de parâmetros (Query, Header, Cookie, Form) agora se aplica a todos os campos irmãos na mesma localização.
		• 0.155.0 (Breaking): Removidos argumentos **extra depreciados de Path, Query, Header, Cookie, Body, Form e File (usar json_schema_extra).
		• 0.151.0 (Breaking): Corpos JSON agora diferenciam null explícito de valor omitido.
		• 0.146.0 (Breaking): Parâmetro root_path depreciado em FastAPI() (usar via CLI --root-path).
		• 0.143.0 (Breaking): Configuração automática de exportadores OpenTelemetry passou a ser opt-in (FASTAPI_OTEL_AUTO_CONFIGURE=true).
	• Boas práticas antes de atualizar: Fixar as versões atuais (pip freeze > requirements.txt ou uv lock) e testar a atualização em uma branch separada, especialmente por conta das breaking changes em formulários e validação JSON.
• Trecho da doc oficial e parâmetros do CORSMiddleware:
	• Definição de Origem: Combinação de protocolo (http/https), domínio (localhost, 127.0.0.1, myapp.com) e porta (80, 5500, 8000). Por isso, http://localhost:5500 e http://127.0.0.1:8000 são origens distintas (tanto pelo domínio/IP quanto pela porta).
	• Padrões restritivos: allow_methods tem padrão ['GET'], allow_headers tem padrão [] e allow_credentials tem padrão False.
	• Regra literal da doc (FastAPI e Starlette): "None of allow_origins, allow_methods and allow_headers can be set to [''] if allow_credentials is set to True. All of them must be explicitly specified."*
	• Recurso extra documentado no Starlette (Global Enforcement): Se ocorrer uma exceção não tratada na aplicação, o ServerErrorMiddleware pode retornar um erro 500 sem os cabeçalhos CORS se o CORSMiddleware estiver apenas na lista interna de middlewares. Para garantir CORS até em erros 500, o Starlette recomenda envolver a aplicação inteira: app = CORSMiddleware(app=app, ...).
	• Private Network Access (PNA): O Starlette também documenta o parâmetro allow_private_network (padrão False) para requisições de redes públicas para redes privadas/locais (cabeçalho Access-Control-Request-Private-Network: true).
• Esclarecimento das Dúvidas e Observações:
	• Por que o exemplo da doc parece contradizer a regra do ['*']?
		• Na especificação oficial do navegador (Fetch / MDN): Quando Access-Control-Allow-Credentials: true está ativo, o navegador proíbe estritamente o curinga * no cabeçalho Access-Control-Allow-Origin (ele exige a origem exata refletida). Porém, para Access-Control-Allow-Methods e Access-Control-Allow-Headers, os navegadores aceitam * ou, como o CORSMiddleware do Starlette faz na prática (em starlette/middleware/cors.py), o middleware não envia * literal quando recebe ["*"] com credenciais — ele lê os cabeçalhos solicitados no preflight (Access-Control-Request-Headers) e os reflete explicitamente na resposta, além de listar os métodos padrão. O texto da documentação é mais rígido (por segurança e aderência estrita ao texto antigo da spec) do que o código real do Starlette, que já contorna isso dinamicamente no código-fonte.
	• Por que o preview do VS Code carregou sem erro de CORS e o Chrome bloqueou?
		• Confirmado: CORS é uma política de segurança aplicada exclusivamente pelo cliente (navegador) para proteger sessões do usuário. Navegadores padrão (Chrome, Firefox, Edge) bloqueiam a leitura da resposta se o servidor não enviar Access-Control-Allow-Origin. Já ambientes embarcados (como WebViews/iframes internos do VS Code ou ferramentas como Postman/cURL) frequentemente relaxam ou ignoram políticas de Same-Origin / CORS, ou servem o conteúdo sob o mesmo contexto/origem interna, permitindo a leitura sem o cabeçalho.