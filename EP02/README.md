# EP 02 · O lugar geométrico de um vértice de triângulo equilátero

[**Ler a aula em PDF**](lugar_geometrico.pdf) ·
[Assistir ao vídeo](https://www.youtube.com/watch?v=A5f-bZd4HKk)

Fixamos um vértice de um triângulo equilátero e deixamos outro percorrer uma
reta. A partir de coordenadas cartesianas, igualdade dos lados e produto escalar,
determinamos o lugar geométrico do terceiro vértice. Examinamos as duas
orientações e a simetria entre as trajetórias.

A leitura pressupõe álgebra elementar e coordenadas no plano. A nota desenvolve
a derivação algébrica, as equações vetoriais e cartesianas e a verificação das
condições de equilateridade. Também esclarece a variação dos comprimentos e a
reflexão que troca a orientação e o sinal do parâmetro. Os sete exercícios do
apêndice oferecem caminhos para aprofundar o estudo.

## Materiais de estudo

| Arquivo | Conteúdo |
| --- | --- |
| [lugar_geometrico.pdf](lugar_geometrico.pdf) | Nota de aula com demonstrações, figuras e exercícios. |
| [lugar_geometrico.tex](lugar_geometrico.tex) | Fonte LaTeX com figuras em TikZ. |
| [one-note.pdf](one-note.pdf) | Anotações manuscritas. |
| [lugar_geometrico.html](lugar_geometrico.html) | Exploração interativa da construção geométrica. |
| [lugar_geometrico.mp4](lugar_geometrico.mp4) | Animação da solução positiva. |
| [lugar_geometrico.py](lugar_geometrico.py) | Cálculos, verificações simbólicas e geração do HTML e MP4. |

Baixe o HTML e abra-o em um navegador para utilizar pausa, reinício, velocidade,
parâmetro e modo de apresentação. A altura h no HTML corresponde à altura a
da nota. O MP4 mostra a solução positiva, de t = −4 a t = 4, sem áudio.

## Reprodução dos recursos

Na pasta do episódio, instale as dependências e execute a etapa desejada:

```bash
python -m pip install sympy pillow
python lugar_geometrico.py verificar
python lugar_geometrico.py html
python lugar_geometrico.py mp4
```

O comando `python lugar_geometrico.py todos` reúne as três etapas. A geração do
MP4 requer FFmpeg com libx264; o renderizador utiliza as fontes DejaVu Sans/Serif.
Para recompilar o texto, execute duas vezes:

```bash
pdflatex lugar_geometrico.tex
pdflatex lugar_geometrico.tex
```

## Materiais de publicação

Estão disponíveis o [título, a descrição e os capítulos](youtube.txt),
as [tags](tags.txt), as capas para
[YouTube](ThinkMath_EP02_YouTube.png) e
[TikTok](ThinkMath_EP02_TikTok.png) e o
[gerador das capas existentes](gerar_capas.py).

[Voltar ao acervo Think Math](../README.md)
