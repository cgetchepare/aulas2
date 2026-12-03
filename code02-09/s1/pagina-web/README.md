# UTFPR - Cornélio Procópio-PR
# Especialização Avançada em Python
# UC CODE02-09 - Programação Web Front-End
Notas de Aula de Carlos G.F.E.

## Apresentação da Disciplina

Objetivo, Programa, Procedimentos de Ensino e Avaliação, Atendimento.

### Objetivo

Compreender e aplicar os principais conceitos para o desenvolvimento de aplicações para clientes na web.

### Programa

1. Tecnologias fundacionais (fundamentais) e arquitetura cliente-servidor
2. Linguagem de marcação e estilização:  HTML e CSS
3. Design responsivo
4. Padronização, acessibilidade na web e Search-Engine-Optimization (SEO)
5. Manipulação da página web e controle de eventos

### Procedimentos de Ensino

1. Aulas expositivas que serão gravadas e realizadas utilizando slides para apresentação de conceitos.
2. Aulas práticas, que também serão gravadas e em sistema de conferência web, para apresentação de exemplos e atividades.
3. Debate e discussão por meio de fórum de perguntas e respostas.
4. Conteúdo disponibilizado em sistema virtual de aprendizagem (Moodle).

### Procedimentos de Avaliação

|**Item ou Categoria de Nota**|**Sigla da Nota**|**Cálculo da Nota**|
|-|-|-|
|Atividades Semestrais|AS|Média aritmética de todas as atividades propostas|
|Avaliação|AV|Maior nota entre as Avaliações de 1ª e 2ª Chamada|
|Média Parcial|MP|MP = (AS + AV) / 2 \*<br />SE MP >= 7 ENTÃO MF = MP|
|Recuperação|REC|Nota obtida na prova de recuperação|
|Média Final|MF|Maior nota entre MP e REC \*\*<br />SE (REC > MP) E (REC >=7) ENTÃO MF = 7|

Todas as notas serão atribuídas de 0 a 10.
Nota final para aprovação:  MF >= 7.

### Atendimento

* Via canal oficial do Discord.
* Via e-mail:  claitonoliveira@utfpr.edu.br.
* Via Fórum de discussões no Moodle.


## Fundamentos do Front-End

Contexto, JavaScript, Wasm e PyScript.

### O que é Front-End?

O Front-End é a parte visível e interativa ao usuário de uma aplicação web ou aplicativo. É executada no lado do cliente (navegador web ou dispositivo móvel).

### O que é Back-End?

O Back-End é a parte transparente (não visível / bastidores) ao usuário de uma aplicação web ou aplicativo. É executada no lado do servidor (bancos de dados, segurança de dados, processamento de dados complexos, etc.).

### As três camadas do Front-End

O Front-End é formado por três camadas fundamentais que trabalham juntas para a criação das interfaces web:

1. HTML:  estrutura e conteúdo.
2. CSS:  apresentação e estilo.
3. JavaScript (JS):  comportamento e lógica.

### Por que o JavaScript dominou a web?

1. 1995:  Netscape cria o LiveScript (renomeado depois para JavaScript).
2. Anos 2000:  Cada navegador implementa seu motor, mas todos executam JS.
3. 2008:  Google lança o V8 (compilação JIT - Just in Time) => JS se torna mais rápido.
4. 2009:  Ryan Dahl cria o Node.js baseado no motor V8 do Google.

### WebAssembly (Wasm)

* Tecnologia que torna possível executar código Python diretamente no navegador.
* Assim como a JVM (Java Virtual Machine) é alvo para Java/Kotlin, Wasm é alvo para múltiplas linguagens no browser.

Vantagens:

1. Portabilidade:  um mesmo arquivo .wasm roda (executa) em qualquer navegador moderno.
2. Desempenho:  pode ser mais rápido que JS para tarefas intensivas.
3. Segurança:  roda em uma sandbox isolada do sistema operacional.
4. Independência de linguagem:  C, C#, Rust, Go, Python, etc. podem ser compiladas para Wasm.

### Pyodide e PyScript

||**Pyodide**|**PyScript**|
|-|-|-|
|**O que é?**|CPython compilado para Wasm|Camada de abstração sobre Pyodide|
|**Analogia**|Motor V8 (baixo nível)|React (alto nível)|
|**Fornece**|Interpretador Python no browser|Tag HTML (**<py-script>**, <br />**<py-config>**)|
|**Público**|Controle total (cientistas de dados)|Experiência HTML tradicional|
|**Relação**|Pode usar sem PyScript|Sempre usa Pyodide por baixo|

### Fluxo de execução do PyScript no navegador

Sequência de eventos:

1. Navegador baixa HTML e começa interpretação.
2. Encontra tag PyScript => baixa runtime (JS + Pyodide/Wasm).
3. Pyodide é inicializado (interpretador Python na memória).
4. Código Python é enviado ao interpretador.
5. Python manipula DOM via bridge JavaScript.
6. Resultado é refletido na interface.

Tempo de carregamento inicial:  2-6 segundos (primeira visita).

### Quando usar Python no Front-End?

* Ciência de dados e análise exploratória online.
* Educação e treinamento em Python.
* Ferramentas internas corporativas.
* Prototipagem rápida de interfaces para scripts Python.
* Dashboards de dados offline.


## Arquitetura Cliente-Servidor

O ciclo de vida de uma requisição HTTP.

### O modelo cliente-servidor web

**Cliente**:  O cliente é o programa ou aplicação que faz a **requisição** de recursos a um servidor, renderiza a interface e executa código local.
Ex.)  Navegador web Google Chrome.

**Servidor**:  O servidor é um programa que recebe pedidos, processa dados, devolve **respostas** (HTML, JSON, arquivos).
Ex.)  Servidor HTTP Apache.

**Comunicação**:  As requisições e respostas (**comunicação**) utilizam um protocolo padronizado (HTTP/HTTPS).

|-|-|-|
|Cliente<br />HTML, CSS, JS, PyScript|Comunicação HTTP<br />(Web Requests \& Responses)|Servidor<br />Python, Django, FastAPI<br />Banco de dados (SQL, SQL queries)<br />Armazenamento de dados|
|-|-|-|

### O ciclo de vida da requisição HTTP

Sequência de eventos utilizando um navegador como cliente:

1. Usuário digita a URL ou clica em um link.
2. Navegador consulta DNS para encontrar o IP.
3. Cliente e servidor estabelecem uma conexão TCP.
4. Cliente envia a requisição HTTP ao servidor.
5. Servidor processa, monta a resposta e devolve.
6. Navegador recebe e renderiza o conteúdo.

### Anatomia de uma requisição HTTP

O que o cliente envia basicamente?

|-|-|
|**Método de comunicação**|**GET**:  ler<br />**POST**:  criar<br />**PUT/PATCH**:  atualizar<br />**DELETE**:  remover|
|-|-|
|**URL/Endpoint**|Endereço exato do recurso|
|**Headers**|Metadados (navegador, tipo de conteúdo, tokens)|
|**Body** (opcional)|Dados enviados (formulários, JSON)|

O que o servidor responde basicamente?

|-|-|
|**Status Code**|Exemplos: <br />**200**:  OK <br />**3XX**:  Redirecionamento<br />**404**:  Não encontrado <br />**500**:  Erro no servidor|
|-|-|
|**Headers**|Metadados (cache, tipo, tamanho, cookies)|
|**Body**|O conteúdo real (HTML, CSS, JS, JSON, imagens)|

### Por que entender a arquitetura cliente-servidor é importante?

1. Separação das responsabilidades:  o front-end pode ser feito em PyScript, mas o servidor pode estar rodando em Java, Node.js ou Go.
2. Gestão de dados e desempenho:  não sobrecarregar o servidor com requisições desnecessárias.
3. Comunicação via APIs:  lidar com diferentes formatos de dados, como JSON, e entender por que a interface carregou ou por que falhou.


## Ferramentas de Desenvolvimento

VS Code, Live Server e extensões essenciais.

### VS Code (Ambiente de Desenvolvimento Integrado - IDE)

* Gratuito, leve e multiplataforma (Windows, Mac, Linux).
* Marketplace com milhares de extensões especializadas.
* Suporte a Python, HTML, CSS, Git e terminal integrado.
* https://code.visualstudio.com/download.

### Extensões Recomendadas

|**Extensão**|**Função**|
|-|-|
|Python (Microsoft)|IntelliSense, linting, execução|
|Pylance (Microsoft)|Tipagem, análise estática, performance|
|Live Server (Ritwick Dey)|Servidor local + auto-reload|
|HTML CSS Support (ecmel)|Autocomplete em classes/IDs|
|Prettier Code Formatter|Padroniza a identação e outros aspectos do código HTML, CSS e JavaScript|

### Como instalar extensões no VS Code?

Exemplo de instalação do Live Server:

1. No menu lateral esquerdo, clique no ícone para acessar as extensões.
2. Na barra de busca que aparecer no topo, digite:  Live Server.
3. Selecione a extensão criada por Ritwick Dey (maior número de downloads).
4. Clique no botão Install que aparece na janela aberta com a extensão.

### Live Server

Por que não abrir um arquivo html direto?

1. file:///caminho/index.html  -  Bloqueia Wasm/PyScript por políticas de segurança (CORS).
2. http://localhost:5500  -  Simula um servidor real, permite requisições e carregamento de módulos.
3. Auto-Reload  -  Salva o arquivo e o navegador atualiza automaticamente.
4. Evita cache durante o desenvolvimento.

### Testando o ambiente com Live Server

1. Crie uma pasta pagina-web e abra no VS Code.
2. Na pasta aberta no VS Code, crie um arquivo index.html.
3. No editor, digite apenas o caractere de exclamação (!) e pressione a tecla \[Enter].
4. Clique no botão direito \[BD] do mouse no código html e depois clique em Open with Live Server.
5. Adicione <h1>Minha Página Web</h1> e <p>Em construção...</p> dentro do elemento <body></body>, salve com \[CTRL] + \[S] e observe o navegador atualizar a página automaticamente.

### Principais Atalhos do VS Code

|\[!] ou **html:5** + \[Enter]|Cria a estrutura do html5|
|-|-|
|\[CTRL] + \[']|Abrir / fechar o terminal integrado|
|\[CTRL] + \[SHIFT] + \[P]|Command Palette (busca qualquer comando)|
|\[CTRL] + \[P]|Abrir arquivo por nome (fuzzy search)|
|\[ALT] + \[Z]|Alternar Word Wrap (quebra de linha)|
|\[CTRL] + \[/]|Comentar / descomentar linha ou seleção|
|\[SHIFT] + \[ALT] + \[F]|Formatar documento / Identar código (code format)|
|\[CTRL] + \[B]|Mostrar / ocultar a Side Bar|

### Dicas

|Tema|One Dark Pro ou Material Theme:  reduz fadiga visual|
|-|-|
|Fonte|Fira Code ou JetBrains Mono|
|Organização|Mantenha HTML, CSS e scripts em pastas separadas|


## DevTools

Elements, Console e Network.

### O que é o DevTools?

* Conjunto de ferramentas de desenvolvimento embutidas nos navegadores chamadas coletivamente de DevTools (Developer Tools).

* Permitem inspecionar o estado interno da página, monitorar o tráfego de rede, medir o desempenho e executar código em tempo real.

### Como abrir o DevTools

|**Como abrir**|**Atalho**|**Quando usar**|
|-|-|-|
|Abrir o DevTools|\[F12]|Inspecionar código e utilizar as abas|
|Menu de contexto (botão direito \[BD])|\[BD] > Inspecionar|Quando você quer inspecionar um elemento específico da página, o DevTools abre diretamente na aba Elements com aquele elemento selecionado|
|Atalho de teclado geral|\[F12] ou \[CTRL] + \[SHIFT] + \[I]|Para abrir o DevTools em qualquer momento, na aba atual. No macOS, use: \[CMD] + \[Option] + \[I]|
|Atalho direto para o console|\[CTRL] + \[SHIFT] + \[J]|Quando o objetivo é ir direto ao Console, que é o lugar onde aparecem os erros e onde você pode executar o código. No macOS, use: \[CMD] + \[Option] + \[J]|

### Aba Elements

* Exibe a árvore DOM (Document Object Model) da página, a representação em memória do HTML que foi carregado e interpretado pelo navegador (não é o código HTML original).
* Permite editar HTML/CSS "ao vivo" (alterações não salvam no arquivo original).
* Permite identificar por que um elemento html não aparece.
* Permite observar como <py-script> injeta elementos html na árvore DOM.

### Aba Console

* Exibe logs, avisos e erros de JS e Python (via PyScript).
* PyScript redireciona print() automaticamente.
* Erros comuns:  variável não definida, sintaxe inválida, falha na ponte com DOM.
* Permite executar comandos Python/JS direto na página.
Ex.)  Em Console, digite:  document.title="Teste" (muda o título da página temporariamente, sem salvar no arquivo original).
* Filtra por nível:  Errors, Warnings, Logs, Debug.

### Aba Network

* Consegue identificar o tráfego de dados (comunicação) entre as requisições e as respostas entre cliente-servidor.
* Lista todas as requisições do navegador:  HTML, CSS, JS, .wasm, imagens, APIs.
* Filtra por tipo (Doc, JS, Wasm, Fetch).
* Tempo gasto em DNS lookup (tradução de um domínio para o IP), TCP handshake (estabelecer conexão), TLS, espera pelo servidor (TTFB), download e total.
* Permite monitorar o carregamento de pyodide.asm.wasm (importante para o PyScript).
* Permite diagnóstico rápido:  404 (caminho errado), 500 (servidor), ...

### Fluxo Básico de Debug

1\.	Algo não funciona?
* Abra o Console.
* Leia a mensagem.

2\.	O elemento não aparece?
* Use o Inspect.
* Verifique o CSS/DOM.

3\.	A página demora?
* Network.
* Identifique o gargalo (Wasm, imagem, API).

4\.	Corrija no VS Code
* Salve.
* Live Server recarrega.

5\.	Valide no navegador
* Repita até o comportamento esperado.

### Principais Atalhos e Configurações

|\[CTRL] + \[SHIFT] + \[I] ou \[F12]|Abre o DevTools|
|-|-|
|\[CTRL] + \[SHIFT] + \[M]|Simula o viewport mobile (responsivo)|
|Network > Disable cache|Desabilita o cache para não ver versões antigas|
|Console > Preserve log|Mantém logs após o reload do Live Server|


## HTML5

Estrutura mínima de um documento HTML5.

### Por que HTML5 é a base?

* O navegador só renderiza o que está em HTML.
* HTML define o que existe na página (conteúdo e semântica).
* CSS define a aparência da página HTML (cores, layout, responsividade).
* Python/JS definem o comportamento da página HTML (eventos, dados, interações).

Estrutura mínima obrigatória:

```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Simulador de Viagens</title>
</head>
<body>
    <!-- Conteúdo da aplicação aqui -->
</body>
</html>
```

