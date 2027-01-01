# Manual de design (ler junto com ESTILOS.md; em conflito, ESTILOS.md vale)
Estudo de 03/12. Fontes publicas:
- https://buffer.com/resources/social-media-design-tips/
- https://www.adobe.com/express/learn/blog/design-tips-for-social-media-graphics
- https://cursa.app/pt/pagina/conceitos-basicos-de-design-para-redes-sociais
- https://yosefk.me/blog/meta-ads-safe-zones-complete-guide-2026/ (blog de terceiro sobre anuncios; nao conferido na Meta)

## Antes de desenhar
Escrever uma frase: para quem e, e o que a pessoa deve fazer. Uma mensagem por arte.
## Principios
- Hierarquia: o mais importante e o maior e o primeiro a ser visto.
- Contraste: tamanho, peso e cor; texto sempre legivel sobre a foto (usar degrade).
- Alinhamento e proximidade: mesma margem; o que e relacionado fica junto.
- Espaco vazio valoriza o destaque; nao preencher por preencher.
- Equilibrio e direcao: o olho vai da foto/titulo ate o botao.
- Consistencia: mesma paleta, fontes, logo; reutilizar modelos.
- No maximo 1-2 fontes; paleta: principal, destaque e 1-2 neutros.
- Texto curto; testar a leitura em tamanho de celular (miniatura de ~360px de largura).
## Anuncios (se for impulsionar)
A fonte indica deixar livre ~14% no topo, ~35% embaixo (~670px) e ~6% nas laterais. Os modelos atuais (botao em 1510-1660) NAO atendem: fazer versao propria para anuncio.
## Checklist antes de enviar
[ ] uma ideia  [ ] titulo legivel na miniatura  [ ] nada cortado ou sobreposto  [ ] area segura
[ ] foto nitida  [ ] portugues revisado  [ ] CTA unico  [ ] regras de conteudo respeitadas

## Estudo de 09/12/2026: texto sobre foto (legibilidade)
Fontes: https://www.nngroup.com/articles/text-over-images/ e https://smashingmagazine.com/2023/08/designing-accessible-text-over-images-part1
- Meta de contraste (WCAG 1.4.3): 4,5:1 para texto pequeno (apoio, @) e 3:1 para texto grande (titulo). Medir no PIOR pixel atras do texto, nao na media.
- Degrade longo marinho de baixo para cima ("floor fade") em vez de corte seco; texto na parte baixa, onde o escurecimento atrapalha menos a foto.
- Logo e @ tambem precisam de scrim no topo: foto clara (parede branca, ceu) derruba o contraste (medi 1,9:1 antes de reforcar; 6,7:1 depois).
- Testar o pior caso: fotos claras exigem mais sombra; uma foto nao prova o modelo.
- Titulo de 2 linhas dentro da margem de 96px (a 3a linha bateu no texto de apoio).
- Modelo: ferramentas/gen37-D6-foto-degrade-longo.py (mede o contraste ao gerar). Adotado pelo Matheus em 09/12/2026 (ver ESTILOS.md).
Nao verificado: valores exatos de opacidade (as fontes nao dao; os meus vieram de teste) e se a Meta corta/escurece algo no story.

## Estudo de 16/12/2026: composicao com foto (onde pôr o assunto e o texto)
Fontes: https://www.adobe.com/creativecloud/photography/discover/photo-composition e https://www.shutterstock.com/blog/composition-photography-tips
- Assunto da foto num ponto de terco (grade 3x3), nao no centro: no D7 o carro fica no terco direito e o titulo ocupa o lado e a base vazios.
- Equilibrio nao e simetria: o assunto de um lado e equilibrado pelo espaco vazio do outro. Esse vazio (escuro) e onde entram logo e @.
- Um unico ponto focal por foto; escolher foto com bordas escuras e sem outro elemento claro competindo.
- Linha-guia (estrada, cerca, calcada) que leve o olho do assunto ate o titulo; checar com a grade (`--guia` no gen54).
- Escolher/recortar a foto pensando no texto: espaco vazio tem de existir ANTES de pôr o titulo. Se o assunto for pequeno, ampliar o recorte (no gen54: largura 1380px, espelhada e deslocada).
- Modelo: ferramentas/gen54-D7-composicao-tercos.py (contraste medido: @ 7,3:1, titulo 12,1:1, apoio 10,6:1). Espelhar foto so se nao houver texto, placa ou logo legivel nela.
Nao verificado: as fontes sao de fotografia, nao de stories; a regra dos tercos vale como guia, nao testei se muda alcance. A Adobe nao deu medidas de area segura de Stories (as nossas, y=250 a 1670, seguem as do ESTILOS.md). As paginas vieram de copia em cache (datas de 02 a 14/12).
- Feedback do Matheus (17/12): o D7 ficou parecido demais com o D1/D6 (foto em cima, titulo embaixo). Variacao de verdade muda a ESTRUTURA: D8 (ferramentas/gen55-D8-titulo-topo.py) poe o titulo no topo, foto de fundo inteiro e o carro no terco inferior; placa desfocada.

## Estudo de 17/12/2026: hierarquia tipografica (escala, caixa alta, cor)
Fontes: https://www.smashingmagazine.com/2022/10/typographic-hierarchies/ e https://toptal.com/designers/typography/typographic-hierarchy
- 3 niveis bastam: palavra-titulo, kicker/apoio, botao. Diferenca de 1-2 pontos nao cria contraste: o salto tem de ser grande (no D9, palavra de 234px contra apoio de 46px, ~5x).
- Deixar UMA palavra (o assunto) gigante, ajustada a largura das margens (888px): le na miniatura sem depender do resto.
- Kicker em CAIXA ALTA com espacamento largo (tracking) e em vermelho; caixa alta so em rotulos curtos, nunca no apoio.
- Cor viva so no foco (kicker + 1 palavra do apoio); o resto branco e #c9d3ee. Espaco em volta da palavra a destaca mais que negrito extra.
- Alinhar tudo ao mesmo eixo (margem de 96px) e a uma linha fina vermelha que une kicker e palavra; cuidar do acento (Ó) sem bater na linha.
- Modelo: ferramentas/gen60-D9-palavra-gigante.py (estrutura nova: palavra no meio, foto escura por igual; @ 9,0:1, palavra 10,7:1, apoio 6,6:1; kicker vermelho 3,1:1, vale como texto grande).
Nao verificado: as fontes sao de web/impressao, sem medidas para Stories; a razao 5x e escolha minha. Perfis @consorciosincero e @wesley.ajo NAO vistos (navegador embutido indisponivel nesta rotina; Instagram bloqueia WebFetch). Nada deles foi registrado.
- D9 (Matheus gostou em 17/12): a palavra gigante NAO precisa ser "IMOVEL"; vale qualquer assunto de 1 palavra (VEICULO, PLANO, CARRO...). O gerador aceita palavra, kicker, apoio e foto por argumento e ajusta o tamanho a largura. Palavras longas ficam menores; escolher foto sem placa/texto legivel.

## Estudo de 19/12/2026: uso do vermelho (cor em area, regra 60-30-10)
Fontes: https://www.nngroup.com/articles/color-enhance-design/ , https://www.freecodecamp.org/news/the-60-30-10-rule-in-design/ , https://accessibility.gwu.edu/color-contrast-text-instagram-stories
- 60-30-10: ~60% marinho/foto escura, ~30% branco e #c9d3ee, ~10% vermelho. O vermelho guia o olho; se aparece em tudo, deixa de destacar.
- Cor com o mesmo papel sempre: vermelho = foco/acao (tarja do titulo e botao WhatsApp); nao usar vermelho em enfeite.
- Vermelho pode ser AREA (tarja), nao so palavra: branco sobre #d5101f da 5,4:1 e dispensa vermelho sobre foto (palavra vermelha sobre arvore/ceu claro perdia leitura).
- No maximo 3 cores na arte (marinho, branco, vermelho); com tarja vermelha, o resto do titulo vai todo branco.
- Modelo: ferramentas/gen70-D10-tarja-diagonal.py (estrutura nova: tarja inclinada -5 graus cruzando a foto; @ 6,5:1, apoio 6,7:1). Foto de carro com marca/placa legivel foi descartada.
Nao verificado: fontes sao de UI/web; a proporcao 10% e guia, a tarja do D10 ocupa ~10% por conta propria; a GWU nao trata de faixas atras do texto (o contraste da tarja medi eu). Perfis @consorciosincero e @wesley.ajo NAO vistos (rotina sem acesso ao computador; Instagram bloqueia WebFetch). Nada deles registrado.

## Estudo de 21/12/2026: ritmo e respiro (espaço ativo, macro x micro)
Fontes: https://ixdf.org/literature/article/the-power-of-white-space e https://blog.hootsuite.com/Storyboard-instagram-Stories/ (+ https://www.oberlo.com/blog/instagram-story-design-tips, só consistência e 1080x1920)
- Espaço vazio não precisa ser branco: pode ser foto calma ou marinho liso. Macro = margens e vazio entre blocos; micro = entrelinhas e distância entre título e apoio.
- Espaço ATIVO guia o olho: no D11 o terço superior fica só com a foto (respiro) e um fio vermelho na margem liga título e botão.
- Variar o espaço em volta do item principal o destaca: título em ESCADA (cada linha recuada 64px, a última em vermelho) cria ritmo sem peso extra.
- Micro: entrelinha ~1,05 no título e ~1,3 no apoio; apoio recuado no mesmo eixo do título.
- Sequência: manter identidade (paleta, fonte, logo) e variar a disposição; até 10 telas (conclusão maior segundo a Hootsuite); começar e terminar com a marca.
- Modelo: ferramentas/gen80-D11-escada-respiro.py (estrutura nova: respiro em cima, escada + fio vertical; @ 4,8:1, título 5,5:1, vermelho 3,6:1 e apoio 9,5:1, medidos).
Não verificado: o IxDF não dá medidas e diz não haver regra fixa; os 64px, o terço vazio e as entrelinhas são escolha minha; a Hootsuite não trata de ritmo (só consistência/até 10 telas). Perfis @consorciosincero e @wesley.ajo NÃO vistos (rotina sem acesso ao navegador do computador; Instagram bloqueia WebFetch). Nada deles registrado.

## Estudo de 23/12/2026: alinhamento e eixo único (grade, lado direito)
Fontes: https://blog.thenounproject.com/?p=8085 (alinhamento e grades) e https://helpx.adobe.com/express/mobile/publish-and-share/set-safe-zones.html (zonas seguras)
- Um EIXO só: título, apoio e contato presos à mesma margem. Alinhar à direita desacelera a leitura e dá ênfase; só vale para texto curto (4 linhas de 1-2 palavras), nunca para parágrafo.
- Objeto-âncora: o fio vermelho na margem (x=976) é o eixo fixo; o resto se alinha a ele. Alinhamento à esquerda segue o padrão (D11); o da direita é a variação.
- Estrutura nova: degradê HORIZONTAL (da direita para a esquerda) em vez de vertical; foto espelhada põe o assunto à esquerda e o texto na coluna escura da direita. Espelhar só foto sem placa ou texto.
- Quebrar a grade sem critério prejudica a coesão (Noun Project): quando variar o eixo, variar tudo junto (título, apoio, contato, fio).
- Modelo: ferramentas/gen90-D12-eixo-direita.py (medido: @ 13,6:1, título 11,9:1, vermelho 3,6:1, apoio 7,8:1, número 11,4:1).
Não verificado: a Adobe não dá medidas das zonas seguras (só liga as guias no editor); mantive y=250 a 1670 do ESTILOS.md. O Noun Project é de impressão/web, sem dados de Stories; o efeito do alinhamento à direita no alcance não foi testado. Perfis @consorciosincero e @wesley.ajo NÃO vistos (rotina sem o navegador do computador; Instagram bloqueia WebFetch). Nada deles registrado.
- D12 adotado pelo Matheus em 24/12/2026 (ver ESTILOS.md).

## Estudo de 25/12/2026: padrão de leitura em Z (onde o olho passa)
Fonte lida: https://www.freecodecamp.org/news/how-to-use-viewing-patterns-in-your-website-design (a página do IxDF sobre o mesmo tema apareceu na busca, mas não consegui abrir)
- Z: o olho vai em linha no topo, desce na diagonal e termina em linha na base. Pôr os itens ao longo desse caminho: marca e título no topo, imagem na diagonal, chamada final na base. A fonte indica o Z para landing page e apresentação; F (título e CTA no topo e à esquerda) é para muito texto.
- Para Stories, que têm pouco texto, o Z serve: título no alto à esquerda, foto deslocada para a direita (cria a diagonal), apoio embaixo à esquerda e contato embaixo à direita (fim do Z).
- Estrutura nova: fundo marinho LISO, foto em MOLDURA (não full-bleed) com bloco vermelho deslocado atrás; o vermelho é área de apoio da foto, sem texto sobre ele.
- Modelo: ferramentas/gen100-D13-percurso-z.py (texto só sobre marinho liso: branco 16:1, apoio 10,7:1, vermelho #ff3b47 4,5:1).
Não verificado: a fonte é de web, sem dados de Stories nem de alcance; a posição de cada item no Z é escolha minha; o ESTILOS.md manda foto de fundo inteiro quando há foto, então o D13 é só variação para o Matheus decidir. Perfis @consorciosincero e @wesley.ajo NÃO vistos (rotina sem o navegador do computador; ligar "Require this computer" na rotina). Nada deles registrado.

## Estudo de 27/12/2026: foto em duotone (tratamento de cor da foto)
Fontes: https://learn.g2.com/duotone-effect (cópia em cache de 20/12) e https://communications.uoregon.edu/uo-brand/visual-identity/photo-color-treatments
- Duotone = só 2 cores, de tom bem diferente (aqui marinho #061233 nas sombras e #c9d3ee nas luzes, com #1f3f8f no meio): a foto passa a ter a paleta da marca e perde cor que compete (verde, laranja, céu).
- Converter para tons de cinza e subir o contraste ANTES de colorir; o duotone ajuda o texto sobre foto e unifica uma série de fotos de bancos diferentes.
- Escolher foto pouco detalhada; o duotone apoia, não é o foco. A UO evita duotone em rosto nítido (nas nossas fotos de imóvel/veículo não há).
- Duotone NÃO dispensa scrim: luzes da foto (#c9d3ee) continuam claras; mantive degradê marinho na base e no topo.
- Estrutura nova (D14): foto em coluna de altura total à direita, coluna marinha à esquerda com o TÍTULO GIRADO 90° (2 palavras, a última em vermelho, ~236px); o vermelho é só o fio e a palavra.
- Modelo: ferramentas/gen110-D14-duotone-lateral.py (medido no pior pixel: @ 14,4:1; kicker vermelho 4,6:1; apoio 11,1:1; número 18,4:1). Título girado só com 2 palavras curtas (lê-se de baixo para cima; não usar em frase longa).
Não verificado: as fontes são de design/branding web, sem dados de Stories nem de alcance; o G2 quase não trata de legibilidade; as cores intermediárias e o título girado são escolha minha (leitura do título girado no celular não testada). Perfis @consorciosincero e @wesley.ajo NÃO vistos (sem o navegador do computador nesta rotina; ligar "Require this computer"; Instagram bloqueia WebFetch). Nada deles registrado.
- D14 adotado pelo Matheus em 28/12/2026 (ver ESTILOS.md).

## Estudo de 29/12/2026: camadas e sobreposição (profundidade)
Fontes: https://www.canva.com/learn/how-to-create-depth-in-design/ e https://opentextbc.ca/graphicdesign/chapter/3-3-compositional-principles-strategies-for-arranging-things-better/
- Profundidade vem de CAMADAS: fundo liso, foto, palavra na frente. Quadro/janela sobre a cena lê como "olhar por uma janela" (Canva).
- Sobreposição cria profundidade e movimento, mas "destrói a legibilidade" em texto corrido: só em palavra de display (1 palavra gigante), nunca no apoio.
- Planos mais claros/maiores na frente e mais escuros atrás: palavra branca na frente, foto escurecida na base do arco, contorno vermelho FINO atrás (sem preenchimento).
- Depois de sobrepor, medir o contraste no pior pixel: a palavra cruza a foto, então a base da foto leva degradê marinho (palavra 5,4:1; kicker vermelho 4,5:1).
- Estrutura nova (D15): foto em JANELA EM ARCO sobre marinho liso, palavra de 300px cruzando a borda inferior do arco, tudo no eixo de 96px; contato só texto embaixo à esquerda.
- Modelo: ferramentas/gen120-D15-janela-camadas.py (medido: @ 16:1, apoio 10,7:1, número 16:1).
Não verificado: as fontes são de design geral, sem dados de Stories nem de alcance; o Canva não trata de legibilidade (a medição é minha); o tamanho do arco e o deslocamento do contorno são escolha minha. Perfis @consorciosincero e @wesley.ajo NÃO vistos (rotina sem o navegador do computador; ligar "Require this computer" na rotina; Instagram bloqueia WebFetch). Nada deles registrado.

## Estudo de 31/12/2026: chamada para ação (CTA) em texto
Fontes: https://www.orbitmedia.com/blog/how-to-design-button/ (cópia em cache) e https://blush.design/blog/post/design-instagram-stories (cópia em cache)
- 5 jeitos de destacar a chamada: posição alta, tamanho maior, contraste forte, espaço em volta e repetição. No D16 uso tamanho (número de 86px, o maior depois do título), contraste (branco sobre marinho 16:1) e espaço vazio embaixo.
- O rótulo diz a ação exata e baixa o compromisso ("É só mandar uma mensagem. Sem pressa." + "CHAMA NO WHATSAPP"); teste: a frase funciona depois de "Quero…".
- Cor de ação reservada: o vermelho só marca foco/ação (palavra do título, rótulo, seta); uma seta fina apontando para o número guia o olho (sem animação, sem botão).
- Título em forma de PERGUNTA que o público já tem ("Dúvida sobre consórcio?") liga o assunto à ação sem prometer nada.
- Estrutura nova (D16): foto em CÍRCULO que sangra pela borda direita, anel vermelho fino deslocado, sem texto sobre a foto; a chamada é o bloco final no eixo de 96px, dentro de y=250 a 1670. Safe zone de 250px confere com a fonte.
- Modelo: ferramentas/gen130-D16-cta-protagonista.py (medido: título e número 16:1, apoio 10,7:1, rótulo vermelho 4,5:1).
Não verificado: as fontes são de web/botões, sem dados de Stories nem de cliques; o "24% mais cliques" da Orbit é de página web e não testei; tamanhos (86px, círculo de 800px) são escolha minha; a Blush não dá medidas de texto. Perfis @consorciosincero e @wesley.ajo NÃO vistos (rotina sem o navegador do computador; ligar "Require this computer" na rotina; Instagram bloqueia WebFetch). Nada deles registrado.

## Estudo de 01/01/2027: grade modular (mosaico de módulos)
Fontes: https://stuffandnonsense.co.uk/blog/modular-grids-for-visually-appealing-layouts/ e https://icons8.com/blog/articles/modular-grid-complete-beginners-guide/ (o NN/g sobre grades deu limite de acesso da ferramenta e não foi lido)
- Grade modular = módulos repetidos em linhas e colunas; módulos vizinhos se juntam em zona maior. Zona grande (2x2) vira o ponto focal, módulos pequenos apoiam. No D17: 3 colunas de 280px, vão de 24px, foto 2x2 + foto 1x1 + 1 módulo vazio.
- Módulo VAZIO é respiro ativo (a fonte: espaço vazio vale tanto quanto o cheio); módulos iguais dão ordem, tamanhos desiguais dão energia.
- Bordas de bloco nas linhas da grade, nunca no vão; vão nunca menor que o corpo do texto (24px contra 30-40px do apoio, ok); mesmo vão em tudo.
- Fotos de assuntos diferentes em módulos diferentes (imóvel grande, veículo pequeno) mostram "dois caminhos" numa tela; etiqueta curta (branco sobre #d5101f, 5,4:1) em vez de legenda.
- Estrutura nova (D17): título no alto sobre marinho liso, mosaico no meio, contato só texto embaixo, sem foto de fundo inteira. Modelo: ferramentas/gen140-D17-mosaico-modulos.py (medido: título e número 16:1, apoio 10,7:1, kicker vermelho 4,5:1).
Não verificado: fontes são de web, sem dados de Stories nem de alcance; 280px, 24px e o módulo vazio são escolha minha; o ESTILOS.md manda foto de fundo inteiro, então o D17 é só variação para o Matheus decidir; o rótulo VEÍCULO sobre foto de trator é licença minha (trator entra em carta de veículo, mas conferir). Perfis @consorciosincero e @wesley.ajo NÃO vistos (rotina sem o navegador do computador; ligar "Require this computer" na rotina; Instagram bloqueia WebFetch). Nada deles registrado.
