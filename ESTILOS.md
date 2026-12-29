# Estilo base: D Azul e vermelho (decisao do Matheus, 03/12)
Ler tambem DESIGN.md (manual e checklist).
Estilo FAVORITO do Matheus. Desde 08/12 o D convive com os demais estilos (ver 'Mescla de estilos' no fim deste arquivo); onde este arquivo disser 'estilo D para todos', vale a mescla. Itens ja aprovados nao mudam.
Referencia: ferramentas/gen11-modelos-D.py (D1, D2, D3). Registrar "estilo": "D" no fila.json. Os 3 stories do dia usam layouts diferentes.
- D1 foto grande no topo com degrade, titulo embaixo. FAVORITO do Matheus: usar em pelo menos um story por dia.
- Pode e deve criar novas variacoes do estilo D (de preferencia partindo do D1) e usa-las.
- D2 titulo, faixa de foto, dados grandes em colunas.
- D3 titulo com muito respiro e objeto em destaque.
- D6 (adotado pelo Matheus em 09/12/2026): variacao do D1 com foto grande ate atras do titulo, degrade longo marinho, titulo de 2 linhas. Gerador: ferramentas/gen37-D6-foto-degrade-longo.py (mede o contraste); exemplo em modelos/D6-foto-degrade-longo/D6.jpg. Foto clara exige scrim mais forte no topo (logo e @). Vale como modelo de estilo D com foto; o padrao novo de 05/12 (foto de fundo inteiro, sem faixa) continua mandando em conflito.
- D11 (adotado pelo Matheus em 21/12/2026): respiro em cima (foto calma), titulo em ESCADA (linhas recuadas 64px, a ultima em vermelho), fio vermelho vertical na margem que desce ate o contato. SEM balao/botao do WhatsApp (ele recusou o botao vermelho e o balao branco): so texto no eixo do titulo, rotulo vermelho 'CHAMA NO WHATSAPP' em caixa alta + numero grande branco. Gerador: ferramentas/gen80-D11-escada-respiro.py.
- D12 (adotado pelo Matheus em 24/12/2026): tudo ALINHADO A DIREITA num eixo so (titulo de 4 linhas curtas, a ultima em vermelho; apoio; contato), fio vermelho vertical na margem direita, foto de fundo inteiro espelhada com o assunto a esquerda, degrade horizontal marinho da direita para a esquerda. Contato so texto (rotulo vermelho + numero branco). Espelhar so foto sem placa/texto legivel. Gerador: ferramentas/gen90-D12-eixo-direita.py.
- D14 (adotado pelo Matheus em 28/12/2026): foto em DUOTONE marinho (#061233 / #1f3f8f / #c9d3ee) numa coluna de altura total a direita; coluna marinha a esquerda com o TITULO GIRADO 90 graus (2 palavras curtas, a ultima em vermelho), fio vermelho vertical entre as duas; kicker vermelho, apoio e contato so texto sobre a base escura da foto. Degrade marinho no topo e na base (duotone nao dispensa scrim). Gerador: ferramentas/gen110-D14-duotone-lateral.py.
- CONTATO SEM BALAO/BOTAO em todos os estilos (pedido do Matheus em 21/12/2026): nas artes NOVAS (stories, feed, Facebook, LinkedIn), nada de botao ou balao para o WhatsApp. Usar texto: rotulo pequeno em caixa alta e espacado ('CHAMA NO WHATSAPP') + numero (53) 99945-8225 grande, no mesmo eixo/margem do titulo, na cor de destaque do estilo (D: rotulo #ff3b47 e numero branco; A e C: rotulo na cor de destaque do estilo e numero na cor do titulo). Referencia: gen80-D11-escada-respiro.py. Itens ja aprovados e modelos antigos (D1 a D10) ficam como estao. Dia so texto: WhatsApp so no ultimo story, como ja era.

## Regras de design
- Area segura: logo, texto e botao entre y=250 e y=1670.
- Cores: marinho #0a1f4d, vermelho #d5101f (destaque no texto #ff3b47), branco, apoio #c9d3ee.
- Uma ideia por story. Hierarquia: titulo (~108px, peso 900) > apoio (~40px) > botao. No maximo uma palavra ou frase curta em vermelho.
- Margem lateral 96px, alinhamento a esquerda, bastante respiro; vermelho usado com parcimonia.
- Uma foto boa por arte; conferir recorte e resolucao. Fotos em ferramentas/fotos/ (variar entre os dias; pedir novas ao Matheus).
- Banco de fotos (08/12): ferramentas/fotos/banco/imoveis/ e veiculos/ (15 cada) e comercial/ (5 predios comerciais), verticais, Pexels (uso comercial, sem atribuicao obrigatoria). Autor e link em ferramentas/fotos/banco/catalogo.csv. Sem pessoas reconheciveis, placas ou logos em destaque.
- Conferir sempre: sobreposicao, contraste, portugues.

## Aprendizados do Matheus (03/12)
- Prefere foto realista a desenho. Usar fotos dele, das artes dele ou do banco (ferramentas/fotos/); nunca apresentar como obra ou cliente real.
- Pouco texto: titulo forte, poucos itens, uma chamada clara.
- NAO usar "liberacao antecipada" (nao confirmada no regulamento HS; vale mesmo que a instrucao da tarefa cite).
- Nao fazer arte sobre "o consorcio aumenta" (ele dispensou no dia 04/12).
- Das referencias dele, aproveitar o visual; nao copiar lance, sorteio, contemplacao, lucro/rendimento nem tabelas de parcelas.

## Variacao D4: a foto e o fundo (aprovada pelo Matheus em 04/12)
- A foto preenche 1080x1920 inteira, SEM camada azul; so sombra escura neutra atras do texto.
- 3 modelos em ferramentas/gen15-D4-foto-fundo.py: cartao de vidro, valor gigante no topo, linha vermelha lateral.
- Preferir foto vertical de pelo menos 1080x1920 (foto deitada fica ampliada e cortada).
- Os valores do exemplo sao de uma oferta avulsa: nao reutilizar em stories da fila.

## Referencia: narrativa em 3 telas (enviada em 05/12; NAO usar, o Matheus achou que fica copiado)
- Tela 1: gancho curto que contraria o esperado, foto real escurecida ao fundo, texto grande a esquerda, uma palavra em destaque, seta para a proxima.
- Tela 2: mesma foto, mais escura, com os desejos reais da pessoa (moradia, carro, negocio).
- Tela 3: fundo liso, uma frase de fechamento e muito respiro.
- Usar a estrutura e o visual com a identidade Melior (vermelho no destaque, nao o dourado). NAO copiar o texto, a marca nem a foto do outro perfil; nao prometer rentabilidade nem resultado.
- Ideal: foto vertical do proprio Matheus (mesa, notebook, cafe), sem dados de clientes visiveis na tela.

## Variacao D5: convite com foto real (gravada a pedido do Matheus em 05/12)
- Foto vertical real dele preenchendo a tela, sombra neutra, titulo curto CENTRALIZADO (uma palavra em vermelho), uma linha de apoio, botao WhatsApp. Sem seta, sem numeracao, sem caixinha falsa.
- Gerador: ferramentas/gen17-D5-convite-foto.py (exemplo com fotos/cafe-melior-vertical.jpg).
- PRIORIZAR fotos assim nos proximos lotes: reais, em pe, do dia a dia dele, com a marca Melior quando houver e espaco para texto. Sem dados de clientes visiveis.
- A narrativa em 3 telas (gen16) NAO usar: ficou parecida demais com a referencia.

## Tema proibido: seguro prestamista (decisao do Matheus, reafirmada em 05/12)
NAO falar de seguro prestamista em arte nem legenda (nem como item de lista). Vale mesmo que a instrucao da tarefa cite.

## Padrao novo (decisao do Matheus em 05/12): substitui os layouts D1-D3 quando conflitar
- Arte COM foto: a foto e o fundo inteiro (1080x1920), com sombra neutra so atras do texto (estilo D4/D5). Nada de foto em faixa ou caixa.
- Arte SEM foto: fundo PRETO e so o texto (sem barras, formas ou icones). Mantidos logo, @ e WhatsApp em texto.
- Pedir fotos verticais ao Matheus: as deitadas ficam ampliadas e perdem nitidez.
- Itens ja aprovados nao mudam, a menos que ele peca.

- Nao fazer arte de apresentacao pessoal (o publico ja conhece o Matheus). Trazer assunto novo; investir/patrimonio sem prometer rendimento.

## Rotina diaria (pedido do Matheus em 05/12)
- 5 stories todo dia: 3 as 06:30, 1 as 12:30 e 1 as 19:30 (acaba a alternancia).

## Formato "carrossel de texto" (referencia enviada pelo Matheus em 05/12; usar quando ele pedir carrossel/feed)
Aprender a estrutura, NAO copiar texto, nome, foto, selo nem historia do autor.
Visual: fundo branco, cara de post de texto: foto redonda + nome + @ no topo, texto preto grande (Inter), alinhado a esquerda, muito respiro, negrito so no essencial. Sem foto de fundo.
Arco em 10 telas (uma ideia por tela, frases curtas, fim de tela puxando a proxima):
1. Gancho com historia familiar ("antes era assim... mas o jogo mudou").
2. Dado oficial gigante, com fonte e data no rodape.
3. Conta concreta em reais ("quanto isso tirou de ti").
4. Dor do publico-alvo (ex.: empresario com dinheiro parado).
5. Aprofunda com exemplo do dia a dia, com dado oficial.
6. Vira a chave: a saida e um conceito com nome (ex.: alavancagem patrimonial).
7. O conceito em 3 pilares numerados, com o risco ("faltou um, vira divida").
8. O detalhe do consorcio que pouca gente conhece.
9. Volta ao gancho inicial e fecha a licao.
10. CTA unico (palavra-chave no direct ou WhatsApp).
Legenda: abre com o numero mais forte.
Regras ao aplicar: voz do Matheus ("tu"); todo numero conferido na fonte oficial na hora de criar; historia pessoal so a real, contada por ele; sem prometer rendimento, valorizacao ou contemplacao.
Pendente de confirmar com o Matheus: a tela 8 trata de reajuste da carta e da parcela, proximo do tema "o consorcio aumenta", que ele dispensou em 04/12. Nao usar ate ele liberar.

## Mescla de estilos (decisao do Matheus em 08/12/2026; substitui 'D para todos')
- O estilo D e o favorito e e o mais frequente (pelo menos 2 dos 5 stories do dia), mas TODOS os estilos entram na rotina: A (creme, serifa, dourado), C (escuro com dourado) e D (azul e vermelho). O estilo B (amarelo e marinho) foi EXCLUIDO pelo Matheus em 08/12 e nao deve mais ser usado.
- Os estilos A e C tambem usam FOTO DE ALTA QUALIDADE do banco (ferramentas/fotos/) como fundo inteiro, com as cores do proprio estilo no texto, no destaque e no botao (ex.: foto + sombra neutra + titulo creme/dourado no C; foto + cartao creme com serifa no A). Tambem vale fundo liso nas cores do estilo, sem foto.
- Variar entre os dias e entre stories seguidos: nao repetir o mesmo estilo em dois stories seguidos e usar os 3 estilos (D, A e C) ao longo do dia, com o D em pelo menos 2 stories. Registrar o campo "estilo" (A, C ou D) no fila.json.
- Nao perder a identidade: logo Melior, @msm.domingues e WhatsApp (53) 99945-8225 sempre no mesmo lugar, mesma tipografia (Inter + serifa nos titulos A/C), margens de 96px, area segura y=250 a 1670, uma ideia por arte, pouco texto.
- Textos antigos de A/C citavam 'liberacao antecipada': reaproveitar so o visual, nunca o texto.

## Todas as redes (pedido do Matheus em 08/12/2026)
- O Agente Design cuida de stories (1080x1920), feed Instagram (1080x1350), Facebook (1080x1350; 1200x630 com link) e LinkedIn (1200x1200), com a mesma identidade e a mesma mescla de estilos. Os tamanhos sao o padrao adotado.
- Instagram vai no fila.json. Facebook e LinkedIn ficam em fila/AAAA-MM-DD/<plataforma>/ e em posts-outras-redes.json (o Agente Postagens publica so Instagram).

## Titulo com assunto explicito (pedido do Matheus em 07/12)
- O titulo deve dizer o assunto sozinho, sem depender do texto de apoio. Ex.: "E se for veiculo, nao precisa ser zero km" (e nao "Nao precisa ser zero km").

## Banco de fotos (enviado pelo Matheus em 08/12/2026)
- Fotos em ferramentas/fotos/banco/imoveis/ (15) e ferramentas/fotos/banco/veiculos/ (15) e ferramentas/fotos/banco/comercial/ (5, predios comerciais), todas verticais (cerca de 1600x2400 ou mais), licenca Pexels (uso comercial). Fonte, autor e licenca de cada uma em ferramentas/fotos/banco/catalogo.csv.
- Preferir estas fotos (verticais e nitidas) as 6 horizontais antigas de ferramentas/fotos/. Variar as fotos entre os dias.
- Sao fotos de banco: usar so como ilustracao, nunca apresentar como obra ou cliente real.

## Story preto com frase de impacto (pedido do Matheus em 09/12/2026)
- Todo dia, 1 dos 5 stories e fundo PRETO so com texto: uma frase curta de impacto (titulo ~120px, uma palavra em vermelho, uma linha de apoio), logo, @msm.domingues e WhatsApp. Sem foto, sem barras ou formas.
- De preferencia o das 19:30. Os outros 4 seguem a mescla (D, A, C com foto), sem repetir estilo em stories seguidos. Registrar "estilo": "D" no fila.json.
- Referencia visual: funcao texto() em ferramentas/gen22-dia-1209.py (story "Daqui a dez anos, onde tu mora?" na versao antiga). Titulo continua com assunto explicito.
- Frase do story preto (pedido do Matheus em 09/12/2026): sempre A FRASE MAIS IMPACTANTE DO DIA, que traga consciencia e um pouco de escassez. A escassez e a do TEMPO (cada mes sem plano e um mes a menos; o tempo nao volta), nunca de vaga, grupo, prazo de oferta ou preco inventados. Sem prometer data, aprovacao ou rendimento, sem numeros inventados, sem lance/sorteio/contemplacao. Os 4 itens aprovados de 10 a 12/12 ficam como estao.

## Proibido: cartas de R$ 50 mil (pedido do Matheus em 09/12/2026)
- NAO usar carta de R$ 50 mil (nem o exemplo oficial de veiculo R$ 50 mil / 100 meses / R$ 580 / R$ 290) em arte nem legenda. Para veiculo, usar creditos de R$ 100 mil a R$ 300 mil (120 meses) ou pesados ate R$ 800 mil (140 meses).

## Meia parcela: sempre "ate a contemplacao" (decisao do Matheus em 11/12/2026)
- Em arte e legenda com meia parcela, escrever "meia parcela até a contemplação" (nao mais "no inicio do plano").
- Substitui, so neste ponto, a regra "nao cite contemplacao". Continuam proibidos: sorteio, lance e prometer data ou contemplacao.
- Itens ja aprovados nao mudam, a menos que ele peca.

## Decisao do Matheus em 15/12/2026 (regra de "investimento")
- Matheus autorizou usar a ideia de INVESTIMENTO / construir patrimonio nas artes (ex.: "Invista no seu patrimonio").
- Continua proibido: prometer rendimento, percentual de retorno, contemplacao ou prazo; dizer que o consorcio "rende" com numeros.

## Tabela de prazos por faixa de crédito (ditada pelo Matheus em 16/12/2026; vale para todo cálculo e texto)
Veículos:
- R$ 50 a 100 mil: 100 parcelas
- R$ 100 a 400 mil: 120 parcelas
- R$ 400 a 800 mil: 140 parcelas
Imóveis:
- R$ 100 a 200 mil: 180 parcelas
- R$ 200 a 400 mil: 200 parcelas
- R$ 500 mil a 1 milhão: 220 parcelas
- R$ 1 milhão a 2 milhões: 240 parcelas
Regras: taxa total 23% no imóvel (22% + 1%) e 16% no veículo (15% + 1%); parcela cheia = crédito × (1 + taxa) ÷ prazo; meia parcela = metade. Exemplo conferido: imóvel R$ 500 mil em 220 meses = R$ 2.795,45 (meia R$ 1.397,73).
Substitui o resumo antigo ("imóvel 180, 200 e 220 meses de R$ 100 mil a R$ 1,5 mi"; "veículo 100 meses até R$ 50 mil, 140 meses para pesados até R$ 800 mil"). Continua proibido usar carta de R$ 50 mil em arte (regra de 09/12).
Pontos a confirmar com o Matheus: a faixa de R$ 400 a 500 mil de imóvel não aparece na tabela; valores exatamente nas divisas (R$ 200 mil de imóvel, R$ 100 mil e R$ 400 mil de veículo) pertencem a duas faixas. Até ele responder, evitar créditos de R$ 400 a 500 mil de imóvel e usar valores dentro da faixa (não na divisa) nos exemplos novos.

## Novidades HS (enviadas pelo Matheus em 16/12/2026): agrícola e pesados, náutico e placas solares
Agrícola e pesados (cartas de veículo):
- Bens: trator, colheitadeira, máquina gafanhoto, escavadeira, retro.
- A própria máquina fica alienada (garantia), por carta de veículo com indexador INPC ou IPCA.
- Válido para máquinas de até 5 anos de uso.
Náutico (cartas de veículo):
- Bens: lanchas, jet ski, barcos.
- O próprio bem fica alienado, por carta de veículo com indexador INPC ou IPCA.
- Válido para bens de até 5 anos de uso.
Placas solares:
- Alienação feita por carta de veículo com indexador INPC ou IPCA.
- As placas NÃO ficam alienadas: fica alienado o veículo deixado como garantia, que deve ter até 10 anos de uso e cobrir o valor do projeto.
Regras ao usar em arte e legenda:
- Nestas linhas o indexador é INPC ou IPCA. NÃO escrever "reajuste fixo de 5%" para elas (o 5% fixo vale para os demais planos). Na dúvida, não citar reajuste.
- Escrever "até 5 anos de uso" para máquinas e náutico (não confundir com os 10 anos dos veículos leves). Placas solares: o veículo de garantia tem até 10 anos de uso.
- Placas solares é assunto novo e bom tema: "Placas solares também entram no consórcio" (sem prometer economia de conta nem retorno).
- Prazos e taxas dessas linhas não foram informados: não inventar parcela, prazo nem taxa. Usar a tabela de prazos de veículos só se o Matheus confirmar que vale para elas.
- Os stories antigos sobre trator, colheitadeira, lancha e linha amarela (05 e 12/12 e 18/12) não citaram a regra de idade nem o indexador; itens aprovados ficam como estão.

## Ciclo de dias: 2 dias só texto, 1 dia com imagem (regra fixa, pedido do Matheus em 17/12/2026)
- Os dias seguem um ciclo de 3: DOIS dias com os 5 stories SÓ COM TEXTO e UM dia com imagem (mescla D, A e C com foto do banco, como nas regras acima). Âncora: 21/12 = texto (1º), 22/12 = texto (2º), 23/12 = imagem; depois repete (24 e 25 texto, 26 imagem...). Ao escolher o próximo dia livre, olhar o dia anterior no fila.json e continuar o ciclo.
- Dia só texto (modelo: gen62/gen63 de 21/12, "casa própria", aprovado pelo Matheus):
  - Fundo PRETO, sem foto, sem barras, formas ou ícones; logo e @msm.domingues em todos.
  - Os 5 textos formam uma SEQUÊNCIA que se completa (gancho, como funciona, exemplo, uso, fechamento), cada um com título de assunto explícito e uma ideia.
  - Cada story com DISPOSIÇÃO E TAMANHOS DIFERENTES (alinhamento esquerda, centro ou direita; palavra-chave gigante; número gigante; texto pequeno acima do título; títulos de 114 a 215px). Não repetir o mesmo layout em stories do mesmo dia. Uma palavra ou frase em vermelho (#ff3b47).
  - WhatsApp (53) 99945-8225 SÓ no último story do dia (o das 19:30, ou o último do dia); nos outros quatro, só logo e @.
  - Registrar "estilo": "D". Mesmas proibições e regras de conteúdo de sempre (sem lance/sorteio, sem prometer, meia parcela "até a contemplação", etc.).
- Dia com imagem: segue a mescla e as regras de foto acima (WhatsApp como nos modelos anteriores).
- O Matheus aprovou os 5 de 21/12 para 06:30; o horário de dias futuros continua o da rotina (3 às 06:30, 1 às 12:30, 1 às 19:30), salvo pedido dele. Aprovação continua explícita dele; o agente não marca "aprovado" sozinho.
- Substitui, neste ponto, "pelo menos 2 dos 5 stories em D, A e C todo dia" e "story preto em 1 dos 5 todo dia": vale o ciclo.

## Dias só texto: preferir CONSCIENTIZAÇÃO (pedido do Matheus em 17/12/2026)
- O Matheus aprovou o dia 22/12 (conscientização, só texto) e pediu "mais desse tipo". Nos dias só texto, priorizar sequências de conscientização: dinheiro que sobra sem plano, patrimônio como hábito, o tempo que não volta, aluguel x plano, onde tu quer estar daqui a 10 anos, planejar cedo.
- Evitar sequências de produto (veículo, tabelas de valores) nos dias só texto, a menos que ele peça; no máximo 1 story do dia com exemplo numérico. Veículo ficou de fora em 22/12 por pedido dele.
- Mesmas regras: escassez só do TEMPO, sem prometer nada, sem números inventados, sem lance/sorteio, sem "o consórcio aumenta", sem apresentação pessoal.

## Ajuste do ciclo (17/12/2026)
- A pedido do Matheus, a sequência de conscientização (só texto) foi para 18/12 06:30 (aprovada), e os stories com foto que estavam em 18/12 foram para 22/12, mantidos os horários e a aprovação. O texto "casa própria" continua em 21/12.
- O ciclo segue assim: 21/12 texto, 22/12 imagem (os antigos de 18/12), depois 23 e 24/12 texto, 25/12 imagem, e repete (2 texto, 1 imagem).
