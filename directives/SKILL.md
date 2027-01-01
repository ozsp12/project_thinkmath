---
name: think-math-episodes
description: "Produzir e revisar episódios do Think Math: brainstorm, notas matemáticas em PDF e LaTeX, descrições com capítulos, SEO, tags, thumbnails e recursos interativos. Usar no repositório ozsp12/project_thinkmath."
---

# Produção de episódios Think Math

Ler [AGENTS.md](AGENTS.md), [fluxo_editorial.md](fluxo_editorial.md) e os materiais
atuais do episódio. Tratar instruções recentes do autor como prioritárias.
Trabalhar em português e manter nomes, links e arquivos já publicados.

## Padrões permanentes de apresentação

Manter o README da root sintético: apresentação curta e tabela com exatamente
uma linha por episódio. Usar as colunas Episódio, Tema e materiais, PDF e Vídeo;
vincular o tema à pasta. Reservar descrições, pré-requisitos e instruções de uso
ao README interno do episódio. Não criar subseções nem parágrafos por episódio
na root e não incluir planejamento ou backlog no índice público.

Reproduzir a seção [Sobre o autor](templates/sobre_o_autor.md) no mesmo template
dos demais repositórios: nome, contatos, ícones, links e quebras de linha
diretamente visíveis, sem details ou bloco recolhível. Não substituir o bloco
por uma biografia resumida. Atualizar o modelo somente quando o autor solicitar
mudanças nos dados ou no padrão.

Antes de produzir uma nota, ler o [template LaTeX](templates/latex.md) e consultar
o fonte e o PDF de referência ali indicados. Preservar o padrão de página,
capa, identificação, tipografia, cabeçalhos e rodapés, adaptando o conteúdo
e as figuras ao tema.

## Dinâmica

1. Identificar o estágio do episódio e discutir a pergunta inicial. Propor uma
   pauta flexível, exemplos, contraexemplos e conexões; deixar a exploração aberta.
2. Após a gravação e publicação pelo autor, ler a transcrição e suas anotações.
   Distinguir o conteúdo gravado das possibilidades discutidas no brainstorm.
3. Conferir domínios, hipóteses, cálculos, casos de igualdade e provas.
   Identificar correções e extensões posteriores. Não inventar expressões
   ausentes, resultados, referências ou acesso a outros chats.
4. Preparar título preciso, descrição com capítulos e tags orientados à pesquisa,
   usando termos naturais. Limitar tags a 500 caracteres, incluindo separadores.
   Extrair tempos da versão final do vídeo ou da transcrição temporizada;
   informar quando a temporização ainda não puder ser verificada.
5. Produzir thumbnails em 16:9 e 3:4, com composição própria para cada formato,
   estética de manuscrito e pouco texto. Usar a ferramenta de imagem disponível
   para ilustrações editoriais; usar TikZ ou código para diagramas matemáticos
   exatos. Conferir fórmulas, proporções, legibilidade e ausência de cortes.
6. Produzir uma nota autônoma e didática em LaTeX article, com PDF, figuras e
   bibliografia verificada. Usar o padrão atual do episódio 01, identificação
   concisa do autor, equações numeradas e referenciadas e paginação centralizada.
   Compilar e inspecionar o PDF antes da entrega.
7. Quando solicitado um recurso interativo, seguir a
   [skill de apresentações](interactive-academic-presentations/SKILL.md).
   Usar o exemplo visual incluído e testar as interações e figuras no artefato real.
8. Registrar a proveniência dos recursos computacionais: módulo, entradas,
   parâmetros e comandos. Manter figuras e animações vinculadas ao modelo
   matemático e documentar dependências; não presumir reprodutibilidade sem teste.
9. Publicar os materiais na pasta do episódio conforme a autorização do autor.
   Atualizar os índices com conteúdo disponível, sem expor o backlog na root.
   Preservar caminhos existentes; criar assets/ em novos episódios quando ajudar
   a organizar recursos, sem mover arquivos publicados apenas por uniformidade.

## Verificação e entrega

Conferir links internos e consistência entre nomes de arquivo, título e conteúdo.
Testar o que foi alterado: documentos, imagens, código ou interações conforme
o caso. Distinguir revisão documental de validação científica ou execução.
Não confundir uma animação finita com demonstração de um enunciado geral.

Fornecer arquivos e uma nota concisa do resultado, com limitações reais.
Preparar materiais não equivale a publicar na conta do YouTube.
