# Think Math · EP 02 · Triângulo equilátero: qual é o lugar geométrico de C?

[**Ler a aula em PDF**](lugar_geometrico.pdf) · [Fonte LaTeX](lugar_geometrico.tex) · [Assistir no YouTube](https://www.youtube.com/watch?v=A5f-bZd4HKk) · [Título, descrição e capítulos](youtube.txt)

Fixamos um vértice de um triângulo equilátero e deixamos outro percorrer uma reta. A partir de coordenadas cartesianas, igualdade dos lados e produto escalar, determinamos o lugar geométrico do terceiro vértice. Examinamos as duas orientações e a simetria entre as trajetórias.

## Animação interativa

[**HTML interativo**](lugar_geometrico.html) · [**Vídeo MP4**](lugar_geometrico.mp4)

Baixe o HTML e abra-o em um navegador. O arquivo original é autocontido e inclui controle de velocidade, pausa, reinício, slider de t, tela cheia e modo de apresentação. A altura h no HTML equivale à altura a utilizada na nota de aula. O vídeo mostra a solução positiva, de t = −4 a t = 4, em 1920 × 1080 pixels, 24 fps, 12 segundos e sem áudio.

## Do vídeo para o caderno

A nota completa a derivação algébrica e apresenta as duas equações vetoriais, as trajetórias cartesianas e uma verificação das condições de equilateridade. Explicita também as correções relativas à variação do comprimento dos lados e à simetria dos parâmetros: a reflexão no eixo vertical troca a orientação e o sinal de t. Os sete exercícios do apêndice são material complementar à gravação.

Os capítulos em [youtube.txt](youtube.txt) foram confrontados com os tempos da transcrição automática disponível; não constituem uma nova conferência audiovisual da gravação. Não foi confirmada a origem da questão em provas ou simulados.

## Materiais

- [Nota de aula (PDF)](lugar_geometrico.pdf) e [fonte LaTeX](lugar_geometrico.tex).
- [Manuscrito original (OneNote)](one-note.pdf).
- [Título, descrição e capítulos](youtube.txt) e [tags](tags.txt).
- [Módulo Python](lugar_geometrico.py): cálculos, verificações simbólicas, HTML e MP4.
- [Gerador de capas](gerar_capas.py), independente do módulo matemático.

## Reprodução computacional

O módulo `lugar_geometrico.py` reúne a função de coordenadas para as duas orientações, 45 verificações simbólicas, a geração do HTML original e o renderizador do MP4:

```bash
python -m pip install sympy pillow
python lugar_geometrico.py verificar
python lugar_geometrico.py html
python lugar_geometrico.py mp4
# Ou execute as três etapas:
python lugar_geometrico.py todos
```

O FFmpeg (com libx264) deve estar instalado para gerar o vídeo; o Pillow utiliza a fonte DejaVu Sans/Serif. O gerador `gerar_capas.py` permanece separado. 

As figuras da nota são produzidas em TikZ no próprio arquivo LaTeX. Compile duas vezes com pdfLaTeX para resolver as referências cruzadas.

Em 31/12/2026, foram conferidos os três links bibliográficos do OpenStax, o vídeo publicado (20 min 48 s), o repositório e os perfis do autor: ORCID, Lattes (redirecionamento oficial), Google Scholar, ResearchGate, GitHub, LinkedIn, página acadêmica, canais do YouTube, Substack, Medium e X. O endereço de e-mail consta como verificado no ORCID; não foi enviada mensagem de teste. O SSRN respondeu com uma verificação de segurança da Cloudflare, que impediu a confirmação direta do perfil. O URL foi mantido por coincidir com o identificador já publicado pelo autor.

[Índice Think Math](../README.md) · [Canal educacional](https://www.youtube.com/@ozlsp12)
