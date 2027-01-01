# Template LaTeX das notas Think Math

Usar a configuração editorial de [EP01/soma_10.tex](../../EP01/soma_10.tex)
como referência principal para novas notas. Consultar também o
[PDF correspondente](../../EP01/soma_10.pdf) para conferir a apresentação.
O arquivo LaTeX da aula é um exemplo completo e compilável; adaptar seu
conteúdo científico e suas figuras ao novo tema, sem duplicar a aula no acervo.

Esta especificação foi extraída dos fontes disponíveis no
[commit d7c7402](https://github.com/ozsp12/project_thinkmath/tree/d7c74023b4278e1b1cf959093db99594d06d62bc).
Ela registra o padrão para as próximas notas, sem modificar os episódios
já publicados. O episódio 02 mantém variações de margens, cores e parágrafos.

## Configuração de página e tipografia

| Elemento | Referência do episódio 01 |
| --- | --- |
| Classe | article, 11 pt, A4. |
| Compilação | pdfLaTeX; repetir até resolver as referências cruzadas. |
| Fontes | Codificação T1 e Latin Modern. |
| Margens | Laterais de 22 mm; superior e inferior de 23 mm. |
| Cabeçalho | Altura de 15 pt; identificação da série e episódio à esquerda, título curto à direita. |
| Rodapé | Número da página centralizado; filete de 0,4 pt. |
| Parágrafos | Recuo de 1,2 em; espaço entre parágrafos de 2 pt; texto justificado. |
| Ajuste de linhas | emergencystretch de 2 em e raggedbottom. |
| Cores | Azul 19364A e cobre A43F19, usados com moderação. |
| Seções | Títulos em azul, negrito; seção large e subseção normalsize. |
| Legendas | Fonte small, rótulo em negrito azul, separador por ponto. |

O preâmbulo de referência usa fontenc, lmodern, amsmath, booktabs, tikz,
fancyhdr, geometry, titlesec, caption e hyperref. Acrescentar pacotes apenas
quando o conteúdo exigir; não transportar macros específicas das bolinhas
ou de outra figura para uma aula que não as utilize.

## Estrutura da nota

1. Capa sem cabeçalho e sem número visível, com título, ilustração matemática
   em TikZ e nome do autor. Usar desenho relacionado ao problema, com estética
   acadêmica e espaço equilibrado.
2. Página 2 reservada à identificação concisa do autor: nome, afiliação,
   e-mail, ORCID e perfis acadêmicos e de divulgação. Não acrescentar
   biografia extensa ou colocar os dados em notas de rodapé.
3. Página 3 com o título da aula repetido, prefácio breve e desenvolvimento.
   Explicar os pré-requisitos e o encadeamento da investigação.
4. Referências na ordem de citação; apêndices após as referências, quando
   necessários. Não impor quantidade fixa de páginas ou seções.

Dados confirmados para a identificação: Osvaldo L. Santos-Pereira, PhD;
Instituto de Física, Universidade Federal do Rio de Janeiro (UFRJ);
olsp@if.ufrj.br; ORCID https://orcid.org/0000-0003-2231-517X.
O episódio 01 contém a identificação abreviada; a afiliação aparece no
episódio 02 e deve ser mantida nas novas notas.

Os perfis e contatos devem coincidir com o
[modelo Sobre o autor](sobre_o_autor.md). No PDF, usar tabelas tipográficas
e hyperlinks, conforme as notas existentes, em vez de copiar o HTML do README.

## Texto e matemática

Abrir as seções com um parágrafo que explique seu objetivo. Usar parágrafos
fluentes e definir símbolos, domínios e hipóteses antes dos resultados.
Preservar explicações didáticas e explicitar o passo que liga uma equação à
seguinte. Separar conjecturas, exemplos, demonstrações e extensões do vídeo.

Numerar e referenciar as equações em destaque com label e eqref. Usar align,
aligned ou subequations quando necessário; organizar resultados relacionados
em uma linha apenas quando permanecerem legíveis. Não colocar equações em caixas.
Esse critério editorial orienta as novas notas mesmo quando um exemplo anterior
contém expressões sem numeração.

Usar figuras exatas em TikZ ou produzidas pelo código do episódio, com legendas,
rótulos e referências no texto. Conferir colisões, escalas e consistência da
notação. Usar tabelas quando elas esclarecem correspondências ou comparações.

Manter as referências em BibTeX quando houver bibliografia, com dados conferidos,
capitalização protegida e DOI ou URL. Não transportar referências de outra aula
sem pertinência ao novo assunto.

## Reaproveitamento e verificação

Partir do fonte do episódio 01 e conservar a configuração acima. Atualizar
título, identificação do episódio, metadados PDF, capa e conteúdo. Preservar
os dados do autor. Não deixar marcadores provisórios no material entregue.

Evitar vazios desnecessários nas páginas de conteúdo, sem forçar compressão
tipográfica. A capa e a página de identificação têm composição própria.
Não adotar quebras rígidas apenas para imitar a paginação de outro episódio.

Compilar, resolver referências e inspecionar todas as páginas. Conferir margens,
cabeçalhos, fórmulas, figuras, links e caracteres acentuados. Entregar o PDF e
as fontes necessárias à reprodução. Uma alteração neste guia não equivale
à recompilação ou validação científica dos PDFs já publicados.
