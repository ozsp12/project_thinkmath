# Think Math · Fluxo editorial

Think Math é uma playlist de exploração matemática de Osvaldo L. Santos-Pereira. Cada episódio acompanha o autor pensando, escrevendo e falando na mesa digital. O objetivo é desenvolver o pensamento matemático por meio de perguntas, contas, desenhos, conjecturas, tentativas, correções e generalizações, com uma abordagem lúdica e uma reflexão explícita sobre o próprio raciocínio.

A pauta oferece pontos de partida e caminhos possíveis. O desenvolvimento da gravação permanece aberto. Cada episódio dá origem a uma aula escrita, organizada para estudo independente.

## Coordenação do projeto

A conversa central do projeto coordena a identidade da série, as pautas, as decisões editoriais e o acompanhamento dos episódios. Conversas específicas podem desenvolver cada aula. O assistente atua na organização, revisão matemática, preparação dos materiais e manutenção do repositório; o autor conduz a gravação e publica o vídeo.

Para retomar um episódio em outra conversa, consultar este documento, o README principal e a pasta correspondente. Usar os arquivos atuais e as fontes fornecidas como referência. O histórico de outra conversa só deve ser tratado como conhecido quando estiver efetivamente disponível.

## Etapas de um episódio

| Etapa | Trabalho | Resultado |
| --- | --- | --- |
| Discussão | Explorar as ideias trazidas pelo autor e identificar uma pergunta inicial. | Problema de partida e possibilidades de investigação. |
| Pauta | Sugerir exemplos, desenhos, perguntas e conexões, sem fixar todas as falas ou a ordem da descoberta. | Pauta breve e flexível. |
| Gravação e publicação | O autor raciocina na mesa digital, grava e publica o vídeo. | Vídeo e respectivo link. |
| Transcrição | O autor fornece a transcrição; tempos e registros visuais são usados quando disponíveis. | Base para reconstruir o que foi discutido. |
| Revisão matemática | Conferir enunciados, hipóteses, cálculos, argumentos e generalizações. | Conteúdo revisado e correções identificadas. |
| Aula escrita | Organizar a exploração em uma nota pedagógica, com demonstrações, figuras e referências pertinentes. | PDF e fontes LaTeX. |
| Materiais do YouTube | Preparar título, thumbnail, descrição, capítulos e tags a partir do conteúdo efetivo. | Arquivos prontos para o autor utilizar. |
| Repositório | Publicar os materiais da aula e atualizar os índices. | Pasta do episódio e links acessíveis no README. |

Título, thumbnail e descrição também podem ser preparados antes da publicação quando o autor já tiver enviado os materiais necessários. A sequência acompanha o trabalho real do episódio.

## Pauta e revisão matemática

Começar por uma pergunta acessível e explicitar o domínio e as hipóteses. A pauta pode indicar exemplos pequenos, desenhos, uma mudança de hipótese, um caso limite ou uma conexão que mereça exploração. Evitar transformar a preparação em um roteiro rígido.

A aula deve mostrar como as perguntas se encadeiam e por que uma escolha de representação ou estratégia ajuda. Preservar tentativas instrutivas, explicando exatamente o que elas contam ou demonstram e onde deixam de responder à pergunta original.

Distinguir exemplo, evidência numérica, conjectura e demonstração. Verificar casos de igualdade, restrições de domínio e condições necessárias para cada generalização. Cálculos computacionais podem apoiar a conferência; uma afirmação geral exige um argumento adequado.

A transcrição pode conter erros de reconhecimento de símbolos ou omitir expressões escritas na mesa. Conferir o vídeo ou os registros visuais quando isso afetar a matemática. Pedir apenas a informação que ainda faltar e identificar qualquer ponto não resolvido.

## Aula em PDF

Seguir o [template LaTeX](templates/latex.md), com configuração extraída do episódio 01 e instruções de adaptação e revisão.

Escrever em português, em LaTeX com classe article, usando o episódio 01 como referência visual inicial: capa ilustrada, página sobre o autor e desenvolvimento da aula. Manter autoria, afiliação e contatos conforme os dados já confirmados no repositório.

Organizar o texto conforme a lógica pedagógica do assunto, preservando a relação com a exploração gravada. Incluir o problema inicial, os passos do raciocínio, as demonstrações, as correções necessárias e questões que permitam continuar investigando. A extensão deve acompanhar a necessidade do tema.

Identificar ampliações desenvolvidas após a gravação e correções de afirmações do vídeo. Não atribuir ao vídeo resultados que só foram estabelecidos na elaboração da nota.

Usar figuras matematicamente exatas, preferencialmente produzidas em TikZ ou por código quando apropriado. Definir símbolos, numerar e referenciar as equações centrais. Incluir referências bibliográficas verificadas, com DOI ou URL quando disponíveis; manter um arquivo BibTeX quando houver bibliografia.

Compilar o PDF, resolver referências internas e inspecionar visualmente o resultado: fórmulas, fontes, figuras, paginação, margens e links. Disponibilizar as fontes necessárias para recompilar a aula.

## Materiais para o YouTube

| Material | Diretriz |
| --- | --- |
| Título | Apresentar a pergunta ou o tema real do episódio, incluindo Think Math e a identificação do episódio quando adequado. |
| Thumbnail | Composições legíveis em 16:9 para YouTube e 3:4 para TikTok, coerente com a identidade da série e com a ideia matemática explorada; texto curto. |
| Descrição | Explicar o percurso do episódio e incluir links confirmados para o vídeo, a aula e outros materiais pertinentes. |
| Capítulos | Marcar as transições reais com timestamps extraídos da transcrição temporizada ou conferidos na gravação, em ordem cronológica. |
| Tags | Entregar em uma linha, separadas por vírgulas, com até 500 caracteres, incluindo espaços e separadores; usar termos pertinentes ao conteúdo. |

Sem uma fonte temporal, preparar os nomes dos capítulos e deixar a temporização pendente. Nunca estimar timestamps como se tivessem sido conferidos. Os capítulos descrevem o vídeo; as ampliações exclusivas do PDF ficam identificadas como material complementar.

Conferir a correspondência entre texto, título, thumbnail e conteúdo matemático. A preparação dos arquivos não equivale à alteração ou publicação de conteúdo na conta do YouTube.

## Organização do repositório

O README principal é uma apresentação acadêmica sintética do acervo: introdução curta e tabela com uma linha por episódio (Episódio, Tema e materiais, PDF e Vídeo). Não criar subseções individuais na root. Reproduzir o [modelo Sobre o autor](templates/sobre_o_autor.md) diretamente visível, sem bloco recolhível.
Não incluir pautas futuras, listas de pendências ou relatórios de operação.
Reservar backlog/ a ideias em desenvolvimento e directives/ à produção.
Nos episódios, priorizar o PDF, o vídeo e os recursos de estudo; explicar
pré-requisitos e reprodução de maneira breve. Manter registros de verificações
operacionais na documentação editorial.

Manter a estrutura existente, com uma pasta por episódio: EP01/, EP02/ e assim por diante. Ideias sem episódio definido permanecem em backlog/. Uma ideia do backlog pode originar mais de uma aula; ela só recebe número quando houver definição do episódio.

| Arquivo ou pasta | Função |
| --- | --- |
| README.md | Apresentação da playlist, aulas disponíveis com descrição breve e links, orientação de leitura e perfil do autor. |
| directives/AGENTS.md | Orientações para assistentes que trabalham no repositório. |
| directives/fluxo_editorial.md | Procedimento de produção e critérios editoriais. |
| EPNN/README.md | Apresentação da aula e links para vídeo, PDF, fontes e materiais complementares. |
| EPNN/nome_do_tema.pdf | Aula pronta para leitura. |
| EPNN/nome_do_tema.tex | Fonte principal da aula. |
| EPNN/referencias.bib | Bibliografia, quando necessária. |
| EPNN/nome_do_tema.html | Demonstração interativa, quando houver. |
| EPNN/nome_do_tema.mp4 | Animação em vídeo, quando houver. |
| EPNN/nome_do_tema.py | Módulo único de cálculos, verificações e geração do HTML e MP4, quando aplicável. |
| EPNN/gerar_capas.py | Gerador de capas, quando necessário. |
| EPNN/figuras/ | Figuras externas necessárias à compilação, quando houver. |
| EPNN/youtube.txt | Título final, descrição e capítulos. |
| EPNN/tags.txt | Tags separadas por vírgulas. |
| EPNN/thumbnail.png ou .jpg | Thumbnail final do episódio. |
| backlog/ | Ideias e materiais preparatórios. |

Os nomes já publicados, como soma_10.pdf e ThinkMath_EP01_YouTube.jpg, permanecem válidos. Usar nomes estáveis e evitar cópias final, final2, v2 ou semelhantes; o Git registra as revisões. Criar arquivos e pastas apenas quando houver conteúdo correspondente.

O README principal apresenta a playlist. A descrição extensa de cada vídeo fica na pasta do episódio. Preservar os links publicados e o padrão existente da seção sobre o autor.

## Conferência de entrega

Antes de concluir uma aula, verificar a revisão matemática, o PDF compilado, a presença das fontes e a correspondência com o vídeo. Conferir os links locais, os timestamps disponíveis, o total de caracteres das tags e a atualização dos READMEs.

Registrar no README do episódio qualquer material ainda pendente. Informar o que foi efetivamente criado e publicado, com links para os arquivos e para o commit. Uma entrega parcial não deve ser descrita como concluída.

[Voltar à playlist](../README.md)
