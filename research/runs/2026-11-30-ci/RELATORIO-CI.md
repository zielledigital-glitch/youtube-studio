# Inteligência competitiva · 3 nichos · 30/11/2026

Segunda etapa sobre a [rodada completa](../2026-11-30-full/RELATORIO.md), focada em três nichos: **POV "Your Life As" histórico**, **explicações científicas 2D** e **economia, dinheiro e negócios animados**. Mercado em inglês, vídeo longo.

Não há canal criado, vídeo produzido nem nicho escolhido. Gastei 0 crédito do TubeLab. Usei só `get_video`, `get_video_transcript`, `get_video_comments` e `get_channel`, mais yt-dlp (só metadados), o RSS público dos canais e as páginas oficiais do YouTube.

Rótulos usados: **Fato** é número ou citação de arquivo salvo. **Inferência** é o que eu deduzo desses fatos. **Julgamento** é opinião minha, com o motivo.

## Resumo

- **Fato: com a amostra ampliada, os três nichos são PROMISING, nenhum VALIDATED.**
  - Juntei os canais da primeira rodada com 29 canais novos achados agora e repontuei com o mesmo `score_niche.py` (`scores.txt`).
  - Em todos, o gate que falha é a **demanda**, a mediana das views medianas por canal. Ficou em POV 49, ciência 47 e economia 35, contra o mínimo de 50.
  - Motivo: os canais novos são, em boa parte, pequenos e recentes, e isso puxa a mediana para baixo.
  - Na primeira rodada, POV e ciência eram VALIDATED com 8 canais. **Não mexi em veredito.** Os dois resultados ficam registrados.
- **Fato: o formato POV está ao mesmo tempo crescendo e saturando.** Em 23 canais, 8 são pequenos e crescendo e 8 estão em queda (momentum abaixo de 0,5).
  - Em queda: Hypothetically, Baldy POV, The Badd Lad, Drewno, stick figurist, Frank Unseen, SideQuest e Time Travelling Guy.
  - Quase todos repetem a mesma escada: "Your Life as Every Level/Rank of…".
- **Fato: na economia, o tema "história do dinheiro" virou clone.** Quatro canais novos e minúsculos publicaram quase o mesmo vídeo com quase a mesma thumbnail (conchas → moeda → papel → cartão → digital):
  - Time In Minutes: "The ENTIRE History of Money in 13 Minutes"
  - The History Room: "The Strange 5,000-Year History of Money..."
  - ChronoShift: "The Evolution of Money | 5000 Years"
  - Zenn: "The ENTIRE History of MONEY"
- **Correção à rodada anterior:** a página oficial do YouTube data a renomeação da política para "inauthentic content" em **15 de julho de 2025**, não em julho de 2026 como disseram os blogs que usei antes (ver [POLICY.md](POLICY.md)).
- **Atenção às regras:** a página oficial anuncia **mudanças no YPP a partir de 1º de fevereiro de 2027**, sem dizer quais. Os limites atuais (1.000 inscritos + 4.000 h, ou 10M de views em Shorts em 90 dias) podem mudar antes de um canal novo chegar lá.

## O que foi coletado

| Coleta | Volume | Arquivo |
|---|---|---|
| Buscas novas (8 queries por nicho × 3 janelas) | 24 queries | `raw/*_views.json`, `raw/year_relevance.json` |
| Canais novos perfilados (não estavam na 1ª rodada) | 30 (29 dentro do tema; Zenn saiu da economia por ser de curiosidades) | `prof/new_all.json` |
| Frequência de publicação (RSS público, últimos 15 uploads, inclui Shorts) | 58 canais | `raw/rss.json` |
| Fórmula de título (skill yt-viral, `swipe.py`) | 2.063 vídeos | `raw/swipe_*.txt` |
| Transcrições lidas (primeiros ~45 s ou o vídeo todo) | 5 vídeos, 3 deles novos nesta etapa | [hooks.md](tubelab/hooks.md) + rodada anterior |
| Comentários (100 por vídeo, TubeLab) | 3 vídeos | `tubelab/comments_*.json` |
| Thumbnails | 54 (melhor outlier de cada canal) | `thumbs/sheet_small.png` |
| Sinais de monetização (descrições) | canais novos | `money_new.json` |
| Regras oficiais do YouTube | 5 páginas | [POLICY.md](POLICY.md) |

---

## Regras oficiais que importam aqui (resumo de [POLICY.md](POLICY.md))

- **Conteúdo inautêntico.** Não pode: "AI-generated content made with generic or unoriginal templates giving the impression of mass production". Pode: "using AI to visualize a unique character and narrative you invented."
- **Conteúdo reutilizado.** Não monetiza o que reaproveita material "without adding significant original commentary, substantive modifications, or educational or entertainment value".
- **Personas de IA em temas sensíveis.** Um canal onde uma persona de IA se apresenta como especialista humano em finanças "will not be allowed to monetize". O exemplo oficial é "AI-generated podcast hosts offering financial guidance". **Isso pesa direto no nicho de economia.**
- **Aviso de IA.** É obrigatório só para conteúdo **realista** (pessoa real fazendo algo que não fez, evento real alterado, cena realista que não aconteceu). Animação claramente não realista não precisa. O aviso "won't limit a video's audience or impact its eligibility to earn money". Em finanças e saúde, o aviso aparece de forma mais visível.
- **Anunciantes.** Violência e morte em contexto "educational... or documentary" são avaliadas com esse contexto. Animação que trata tema controverso de forma "sensational" fica sem anúncio (essa parte li só por resumo).

---

## Nicho 1 · POV "Your Life As" histórico

### Canais pequenos e recentes com melhor desempenho (fatos)

| Canal | Inscritos | Mediana de views | Idade | Intervalo entre uploads (RSS) | Duração mediana | Status |
|---|---|---|---|---|---|---|
| [Born in Lore](https://www.youtube.com/channel/UCBV6H_ZzQHW8O1h7NoiaW_w) | 60,8K | 584.500 | n/d | 2 dias | 11,5 min | pequeno crescendo |
| [Ink Story](https://www.youtube.com/channel/UCDnJWXAo7itiILQqNfkcsQw) | 10,5K | 418.000 | n/d | 7 dias | 18,8 min | pequeno crescendo |
| [In Their Shoes](https://www.youtube.com/channel/UCSZ-btOg0op4YuXk0732kKw) | 6,1K | 113.500 | n/d | 4 dias | 21,4 min | pequeno crescendo |
| [POVrank](https://www.youtube.com/channel/UC3EpqIjfEUiZi1GvWKCWyuA) (novo) | 75,3K | 62.500 | 6,4 meses | 1 dia | 24,9 min | pequeno crescendo |
| [Odd Dude Explained](https://www.youtube.com/channel/UC7Ol7s_cwU3oiBpeK8mfWww) (novo) | 41,5K | 59.500 | 10,7 meses | 2 dias | 19,4 min | pequeno crescendo |
| [You Are History](https://www.youtube.com/channel/UCF7hplqLfOQvZiuiYElxpOg) | 16,9K | 26.500 | 8,8 meses | 15 dias | 11,1 min | pequeno crescendo |
| [TheEmpirePOV](https://www.youtube.com/channel/UCOIlw8T_9IQLyu3yoxGI4_w) (novo) | 6,8K | 14.000 | 9,4 meses | 1,5 dia | 15,7 min | pequeno crescendo |
| [Beariosity](https://www.youtube.com/channel/UC_MkCvtIoZ38WJq3j-4Af2g) | 1,7K | 1.800 | 9,4 meses | 2 dias | 10,1 min | pequeno crescendo |

Outliers (fato, `swipe_POV.txt`): "Your Life as King Baldwin IV" (You Are History, 52,8x a mediana do canal, 1,4M) · "Your Life as Every Level of Medieval Knight" (TheEmpirePOV, 50,6x, 708K) · "What Was It Like To Be Rich In Middle Ages?" (The Basic Ages, 725x, 692K, canal com 1K inscritos) · "Your Life as a U.S. Soldier During the Civil War" (POV History Files, 346x, 257K).

### O que faz clicar
- **Fato (títulos):** a fórmula dominante é "Your Life as [papel]" e "Your Life as Every Level/Rank of [hierarquia]". A variante "Why it sucks to be…" / "What it's like to be…" é a segunda.
- **Fato (thumbnails):** um personagem só, em retrato, de 2 a 4 palavras escritas à mão com uma seta ("Worse than a Slave", "Has NEVER Lost", "King Baldwin IV"), fundo pintado e escuro. Quase todos usam o mesmo traço.
- **Fato (temas dos maiores outliers):** realeza e doença (Baldwin IV), hierarquia militar, e temas sombrios ou sexuais ("Pleasure Slave", "Comfort Woman" duas vezes, "Serial Killer", "Prison Wife").
- **Inferência:** o clique vem de **identidade + sofrimento ou ascensão**. A curiosidade é "como seria sentir isso na pele".

### O que mantém assistindo
- **Fato (transcrições de Baldwin IV e da Concubina Ming):** a estrutura é igual nos dois.
  - "Level 1…" + ano/lugar + idade ("You are 9", "You're 12").
  - Detalhe sensorial concreto (vela, palmas batidas, mãos estapeadas).
  - Uma revelação retida ("He knows what this means. You don't. Not yet.").
  - Subida de nível em nível, com virada emocional (poder vs. solidão).
- **Fato (comentários do Baldwin IV, 100 lidos):** os mais curtidos falam de admiração pelo personagem ("what a legend"). Trazem fatos extras que o vídeo não contou (o sobrinho Baldwin V). Também pedem história alternativa ("what if king baldwin didnt have that disease"). Isso indica interesse, não idade.

### Saturado vs. pouco explorado
- **Saturado (fato + inferência):** "Every Level/Rank of…" aplicado a máfia, CIA, Illuminati, ordens de cavaleiros e universos de games. 8 de 23 canais em queda, a maioria nessa escada. Também saturado: temas sexuais ou chocantes, que além disso **pesam contra anunciantes** (julgamento, pela regra de conteúdo sensacionalista).
- **Pouco explorado (inferência):**
  - Profissões comuns. Os outliers são reis, soldados e concubinas. Quase ninguém faz "o turno de trabalho" de uma pessoa comum.
  - O mesmo lugar através dos séculos.
  - História alternativa pedida nos comentários.
  - Fontes citadas. Nenhuma descrição lida cita fontes. You Are History até avisa "should not be regarded as an authoritative… source".

### Receita além de anúncios (fato, descrições)
Patreon/membership em game.mp4, Lost Legacy e SideQuest. Sponsor em game.mp4 e Wallace. Afiliado em Born in Lore e Hypothetically. Merch em SideQuest. Nada visível nos pequenos que estão crescendo, exceto Born in Lore. **Não é receita, é só o que aparece nas descrições.**

### Três conceitos originais (julgamento, baseado nos dados acima)

**Conceito POV-A · "One Shift" (o turno de alguém comum)**
Você passa um único dia de trabalho na pele de uma profissão do passado, do despertar ao fim do turno, com um "relógio" na tela em vez de níveis.
- Por que (dados): a escada de níveis está saturada e em queda. A estrutura sensorial em 2ª pessoa é o que segura a audiência, e dá para manter. Profissões comuns quase não aparecem entre os outliers.
- Identidade: um relógio de turno como assinatura visual; paleta de cores por século; fecho fixo com "o que esse trabalho virou hoje".
- Risco de desmonetização: baixo (julgamento). Trabalho, não violência gráfica nem sexo.
- Ferramentas grátis: imagens fixas com estilo travado (ChatGPT Images), câmera e relógio em Remotion/HyperFrames, voz Kokoro, FFmpeg. Sem vídeo gerado obrigatório.

Dez ideias:
1. Your Shift as a Lighthouse Keeper, 1885
2. One Day as a Roman Aqueduct Inspector
3. Your Shift as a 1900s Telephone Switchboard Operator
4. One Night as a Victorian Lamplighter
5. Your Shift in a 1920s Ice-Delivery Wagon
6. One Day as a Medieval Bridge Toll Keeper
7. Your Shift as a WWII Codebreaker's Clerk
8. One Day Copying Books in a 1200s Monastery
9. Your Shift as a 1700s Sailing-Ship Cook
10. One Day as a Gold-Rush Assayer, 1849

**Conceito POV-B · "Same Street, 1,000 Years" (um lugar, várias vidas)**
Um único ponto de uma cidade real, e você vive lá em 6 a 8 épocas diferentes. Cada época tem um morador diferente, e o mapa da rua muda entre elas.
- Por que (dados): junta dois formatos fortes da 1ª rodada, POV (validado) e história em mapas (validado), mas que tinha 6 de 12 canais em queda. TimeWarp Cities ("Experience 7 Days in Ancient Rome") mostra interesse pelo lugar, mas com mediana de só 6K, então é sinal, não prova.
- Identidade: o mesmo enquadramento de rua em todas as épocas, como uma "janela" fixa; transição por mapa antigo.
- Risco: baixo. Pesquisa de fontes é obrigatória (julgamento).
- Ferramentas grátis: mapas de domínio público + Remotion; ilustração por época; Kokoro.

Dez ideias:
1. Living on the Same London Corner from 1066 to Today
2. One Street in Istanbul Across 8 Empires
3. Your Home by the Nile, Pharaohs to Present
4. The Same Kyoto Alley, Samurai to Bullet Trains
5. One Rio de Janeiro Hill Across 500 Years
6. Your Apartment Block in Berlin, 1900 to 1990
7. A Village in the Alps Through the Little Ice Age
8. One Market Square in Kraków, 1300 to Today
9. The Same Mexico City Lake Shore, Aztec to Megacity
10. Your Farmhouse in the Midwest, 1850 to the Dust Bowl

**Conceito POV-C · "Fork in History" (você decide, a história responde)**
POV em 2ª pessoa com 3 decisões por vídeo. Cada escolha mostra o que aconteceu de verdade com quem decidiu assim, com dados ou relatos da época, e fecha com o caminho histórico real.
- Por que (dados): os comentários pedem história alternativa ("what if king baldwin didnt have that disease"). O "what if" de sobrevivência foi validado na 1ª rodada (Your Other Life, 1,4M). A decisão dá um motivo extra para assistir até o fim (inferência).
- Identidade: um cartão de escolha fixo (A/B) e um "placar de sobrevivência" ao fim.
- Risco: médio-baixo. Precisa não sensacionalizar morte (regra de anunciantes).
- Ferramentas grátis: as mesmas do POV-A.

Dez ideias:
1. You're on the Titanic's Deck at 1:40 a.m.: Three Choices
2. Pompeii, August 79: Stay or Run?
3. You're a Medieval Peasant When the Plague Arrives
4. Oregon Trail, 1848: Every Decision That Kept People Alive
5. You're a Sailor on Magellan's Voyage
6. London, 1666: The Great Fire Reaches Your Street
7. You're a Clerk in Paris When the Revolution Starts
8. Shipwrecked in 1820 Like the Whaleship Essex Crew
9. You Arrive at Ellis Island in 1907
10. Klondike, 1897: Do You Cross the Chilkoot Pass?

---

## Nicho 2 · Explicações científicas animadas 2D

### Canais pequenos e recentes com melhor desempenho (fatos)

| Canal | Inscritos | Mediana | Idade | Intervalo | Duração | Status |
|---|---|---|---|---|---|---|
| [Bluntly Explained](https://www.youtube.com/channel/UC4ZpfvppuvCefRu3T7p0ojg) | 51,7K | 130.000 | 7,4 meses | 6 dias | 10,8 min | pequeno crescendo |
| [Exard Flash Dream](https://www.youtube.com/channel/UC4so14GtogPnk22h5-UVxJw) | 39,8K | 70.000 | 6,3 meses | 1 dia | 13,3 min | pequeno crescendo |
| [Animated Physics](https://www.youtube.com/channel/UCaNWbEcz3cFJU_VPlv-33bw) | 41K | 14.000 | 4,2 meses | 7 dias | 23,1 min | pequeno crescendo |
| [Animated Chemistry](https://www.youtube.com/channel/UC1CFAeQJ-RBkUZCe2T_d6NQ) (novo) | 9,8K | 9.450 | 3,1 meses | 7 dias | 21,4 min | pequeno crescendo |
| [Disasters Explained](https://www.youtube.com/channel/UCUq1B_mpEgWiNujdZkY0x5w) (novo) | 30,8K | 36.500 | 12,5 meses | 2 dias | 9,8 min | em queda |
| [No Fluff Academy](https://www.youtube.com/channel/UC-W2U1IZzeGm863V3SLRkng) (novo) | 119K | 18.000 | 9,3 meses | 4,5 dias | 15,2 min | em queda |

Outliers (fato): "Calculus Explained Like You Are 5 Years Old" (No Fluff, 211x, 3,8M) · "Every Tornado Type Explained" (Disasters Explained, 98,6x, 3,6M) · "Nobody Explained Maxwell's Equations Like THIS!" (Animated Physics, 62x, 872K) · "Nobody Ever Explained PERIODIC TABLE Like THIS!" (Animated Chemistry, 56,6x, 535K) · "EVERY LEVEL OF DREAMING" (Decoded Minds, 577x, 4,1M).

### O que faz clicar
- **Fato (títulos):** três fórmulas se repetem.
  - "Every [tipo] Explained" (buracos negros, tornados, leis da física)
  - "Nobody (Ever) Explained [X] Like THIS!"
  - "[X] Explained Like You Are 5"
- **Fato (thumbnails):** uma grade com muitos itens ("Every type of black hole"), uma fórmula grande e brilhante (Maxwell), ou uma palavra só, em caixa alta ("CALCULUS").
- **Inferência:** o clique promete **completude** (todos os tipos) ou **finalmente entender** algo que intimida.

### O que mantém assistindo
- **Fato (transcrição de Maxwell, primeiros 50 s):** começa com uma confissão ("for most of my life Maxwell's equations were just wallpaper to me"). Depois vem a vergonha que o espectador também tem ("I nodded like I got it"). Por último, a autoridade e o deslumbre (Feynman: daqui a 10.000 anos, o que vão lembrar da nossa era são as equações de Maxwell).
- **Fato (comentários do Bluntly, 100 lidos):** o próprio criador pergunta "What videos do you guys want to see next?". Há agradecimentos do tipo "you made me intelligent" e espectadores **criando teorias** próprias sobre os buracos negros.
- **Inferência:** quem fica é quem quer **se sentir capaz** de entender. Por isso o tom é de par, não de professor.

### Saturado vs. pouco explorado
- **Saturado (inferência):** "Explained Like You're 5" (aparece em ciência e em economia). "Every level of…" em psicologia (Decoded Minds com cadência quase diária). Escala do espaço (já CROWDED/PROMISING na 1ª rodada).
- **Pouco explorado (inferência):**
  - Química (só Animated Chemistry, com 3 meses de canal) e biologia para adulto (Amoeba Sisters é escolar e está em queda).
  - **A história de como a ciência errou antes de acertar.** O gancho de confissão funciona, e quase ninguém estrutura o vídeo inteiro assim.
- **Sinal de alerta (fato):** Exard Flash Dream e Disasters Explained têm curtidas por view baixas (0,0041 e 0,0037). Como as medianas deles estão abaixo de 50K, o scorer não exclui, mas vale a cautela (julgamento).

### Receita (fato, descrições)
Patreon em Speclizer, Bub Explains e No Fluff Academy. **Curso** e sponsor em No Fluff Academy. Sponsor em Animated Physics. Merch e newsletter em Kurzgesagt (líder).

### Três conceitos originais

**Conceito SCI-A · "We Were Wrong" (a ciência que errou antes de acertar)**
Cada vídeo conta uma ideia científica pela sequência de erros que levou até ela. O espectador "erra junto" antes da resposta.
- Por que (dados): o gancho de confissão de Animated Physics segura; a fórmula "Nobody explained X like this" bate 56 a 62x em dois canais novos; e há o pedido implícito de "me faça entender".
- Identidade: um "caderno de rascunho" que vai sendo riscado; cada erro histórico vira uma página rasgada.
- Risco: baixo. Educacional, fontes citáveis.
- Ferramentas grátis: diagramas 2D (ChatGPT Images + Remotion), equações animadas em HTML/HyperFrames, Kokoro.

Dez ideias:
1. We Thought Heat Was a Fluid for 100 Years
2. Why Everyone Believed in the Luminiferous Aether
3. The Doctor Who Was Mocked for Saying "Wash Your Hands"
4. How We Got the Age of the Earth Wrong by Billions of Years
5. Continental Drift: The Idea Scientists Laughed At
6. Why Atoms Were "Plum Pudding" Before They Were Planets
7. Spontaneous Generation: The Rotting Meat Experiment
8. The Planet Vulcan That Never Existed
9. Why Stomach Ulcers Weren't Caused by Stress
10. N-Rays: The Discovery That Was All in Their Heads

**Conceito SCI-B · "Every Kind Of" com escala do comum ao extremo**
Taxonomias completas ("every type of X"), mas sempre ordenadas numa escada visual do cotidiano até o extremo, com uma régua fixa na lateral.
- Por que (dados): "Every X Explained" deu 54 a 98x em Disasters Explained e boas views em Bluntly. As thumbnails de grade funcionam. A diferença está na régua de escala contínua, que nenhum dos canais vistos usa como assinatura (inferência).
- Identidade: a régua lateral, igual em todo vídeo.
- Risco: baixo. Atenção à saturação, já que a fórmula é popular (julgamento).
- Ferramentas grátis: ícones 2D + Remotion. É o formato mais barato dos três.

Dez ideias:
1. Every Kind of Lightning, From Static Shock to Gigantic Jets
2. Every Type of Volcano Eruption, Ranked by Power
3. Every State of Matter, Including the Weird Ones
4. Every Kind of Star, From Brown Dwarf to Hypergiant
5. Every Type of Ocean Wave, Ripple to Megatsunami
6. Every Kind of Cloud and What It Predicts
7. Every Type of Radiation, From Bananas to Chernobyl
8. Every Kind of Earthquake Wave Explained
9. Every Type of Ice (There Are More Than 19)
10. Every Kind of Magnet, Fridge to Magnetar

**Conceito SCI-C · "Cutaway 2D" (a ciência dentro de objetos do dia a dia)**
Objetos comuns abertos em corte 2D, como um diagrama técnico animado, explicando o fenômeno físico ou químico dentro deles.
- Por que (dados): na 1ª rodada, "how it works" em 3D foi VALIDATED com o maior sinal de dinheiro (88), mas exige 3D, que é inviável no seu setup. Corte em 2D leva o mesmo apelo para um custo que dá para pagar (inferência). Speclizer ("Inside the Engine Behind GTA VI", 55,6x) mostra apetite por "o que tem dentro".
- Identidade: estilo de prancha técnica (blueprint), com as peças surgindo uma a uma.
- Risco: baixo.
- Ferramentas grátis: SVG/HTML em Remotion ou HyperFrames. É o mais adequado para 8 GB de RAM.

Dez ideias:
1. What Actually Happens Inside a Microwave Oven
2. The Physics Inside a Refrigerator, Step by Step
3. Inside a Smoke Detector (Yes, It's Radioactive)
4. How a Touchscreen Knows Where Your Finger Is
5. The Chemistry Inside a Lithium Battery
6. What Happens Inside an Induction Cooktop
7. Inside a Pressure Cooker: Why Food Cooks Faster
8. How Noise-Cancelling Headphones Erase Sound
9. Inside a Light Bulb, From Edison to LED
10. The Science Inside a Self-Heating Can

---

## Nicho 3 · Economia, dinheiro e negócios animados

### Canais pequenos e recentes com melhor desempenho (fatos)

| Canal | Inscritos | Mediana | Idade | Intervalo | Duração | Status |
|---|---|---|---|---|---|---|
| [Jet Crumbs](https://www.youtube.com/channel/UCKOMrSEAjR774NfAPMt0FNA) | 37K | 164.000 | 15,8 meses | 8 dias | 11,0 min | pequeno crescendo |
| [PENNY](https://www.youtube.com/channel/UCrq_LwknwB3P9rSWy5CLTvQ) (novo) | 13,8K | 17.000 | n/d | 1 dia | 13,3 min | pequeno crescendo |
| [The Business Vault](https://www.youtube.com/channel/UCgEL0fqNd4eV6-qbqdbzJUQ) (novo) | 10,5K | 6.000 | 3,8 meses | 3,5 dias | 10,0 min | em queda |
| [Bille Finance](https://www.youtube.com/channel/UCl42jG0SdOVmXjcy4MazKvw) (novo) | 27,7K | 4.400 | 9,9 meses | 3 dias | 14,3 min | em queda |
| [Mogulnomics](https://www.youtube.com/channel/UCVXppDCH6pNktlMuA7fcTtQ) | 630 | 1.905 | 0,5 mês | vários por dia | 9,6 min | novo demais |
| [The Finance Note](https://www.youtube.com/channel/UC5SLtkhS-8a0as95ejIOsVw) (novo) | 1,8K | 842 | n/d | 8 dias | 12,8 min | poucos vídeos |

Outliers (fato): "How Private Equity Actually Makes Money (The Full Breakdown)" (The Finance Note, 233x, 196K) · "How Credit Card Companies Make Money From You" (Mogulnomics, 195x, 371K) · "How Five-Star Hotels Make Money" (Business Vault, 109x, 652K) · "Who Does America Owe $40 Trillion? (Explained Like You're 5)" (PENNY, 65x, 1,1M) · "Your Life at Every Level of Credit Score (300 to 850)" (Bille Finance, 57,5x, 253K) · "Index Funds vs Mutual Funds vs Hedge Funds vs ETFs" (Martik Finance, 74x, 2M).

### O que faz clicar
- **Fato (títulos):** "How [empresa ou setor] Makes Money" é a fórmula com mais outliers em canais diferentes (Finance Note, Mogulnomics, Business Vault, Costco). Em seguida vêm o paradoxo com número ("$1.50 Hot Dogs", "$40 Trillion") e as comparações ("Index Funds vs… vs…").
- **Fato (thumbnails):** caricatura grande com expressão exagerada; antes e depois em dinheiro ("$0" → "$40 TRILLION"); prédio em corte com setas de dinheiro. Há caricaturas de pessoas reais (políticos), o que é um risco à parte (julgamento).
- **Inferência:** o clique vem de **"descobrir o truque"** por trás de algo do cotidiano.

### O que mantém assistindo
- **Fato (transcrição do Costco, Mogulnomics):**
  - Começa por um contraste ("a casa subiu 5 vezes… mas o hot dog continua 1,50").
  - Vem uma anedota citada com humor ("Figure it out", que vira bordão).
  - Depois o segredo ("charging you for permission to shop there").
  - Um personagem cliente recorrente funciona como o espectador, e os números são concretos com o ano fiscal.
  - Fecha com um loop: "you're not really a customer. You're a subscriber."
- **Fato (transcrição do Jet Crumbs, rodada anterior):** abre com um fato-paradoxo ("not a single major US airline bought one").
- **Fato (comentários do Jet Crumbs, 100 lidos):** os mais curtidos trazem **analogias próprias** (trem de alta velocidade nos EUA) e experiências pessoais ("I flew in an A380…"). É interesse por sistemas e pelo próprio dia a dia, não prova de renda.

### Saturado vs. pouco explorado
- **Saturado (fato):** "The ENTIRE History of Money" (4 clones novos). "Explained Like You're 5" usado por vários (PENNY, Explained Like You're Five, No Fluff).
- **Em queda (fato):** Business Vault, Bille Finance e Explained Like You're Five. Os três são novos e publicam a cada 1 a 3,5 dias. **Inferência:** cadência alta sem um diferencial não sustenta.
- **Pouco explorado (inferência):**
  - **"Para onde vai cada centavo do preço"** de um produto (o recibo dissecado). Os outliers explicam o modelo da empresa, mas não seguem o seu dinheiro.
  - **Preço de uma coisa ao longo dos séculos**, em vez da história do dinheiro inteira.
  - O híbrido **POV × finanças** ("Your Life at Every Level of Credit Score", 57x) aparece em um canal só.

### Receita (fato, descrições)
Sponsor, Patreon e newsletter no Economics Explained (líder). Curso no LITTLE BIT BETTER. Afiliados no HinExp e no Martik Finance. Merch no Mogulnomics. Ko-fi no Jet Crumbs (descrição lida via TubeLab na 1ª rodada). É o nicho com o maior sinal de monetização (90 na repontuação), **o que não é receita**.

### Regra que muda o desenho do nicho (fato oficial + julgamento)
O YouTube não monetiza canal com **persona de IA se apresentando como especialista humano em finanças**. Então:
- **Nada de "host" de IA dando conselho.**
- Use um mascote desenhado que **explica como sistemas funcionam**.
- Nada de recomendar investimento; aviso "not financial advice"; fontes na descrição.
- Se o vídeo tiver cena realista gerada por IA de pessoa real ou de evento financeiro real, o aviso de IA aparece de forma mais visível em finanças.

### Três conceitos originais

**Conceito ECO-A · "The Receipt" (para onde vai cada centavo)**
Pega um preço do dia a dia e segue cada centavo até quem fica com ele. Um recibo gigante vai sendo "rasgado" em fatias ao longo do vídeo.
- Por que (dados): "How X Makes Money" é a fórmula com mais outliers. O contraste de preço do Costco segurou. Seguir o dinheiro do lado do consumidor não apareceu em nenhum dos 16 canais (inferência).
- Identidade: o recibo como objeto-assinatura, com cada fatia de uma cor.
- Risco: baixo. Explica, não aconselha.
- Ferramentas grátis: tudo 2D (recibo, barras, ícones) em Remotion. Kokoro + FFmpeg.

Dez ideias:
1. Where Every Cent of a $6 Coffee Goes
2. Who Gets Your Money When You Buy a $1,000 Phone
3. The Receipt Behind a $15 Movie Ticket
4. Where Your $60 Video Game Money Really Goes
5. Splitting a $30 Concert T-Shirt Between Everyone Who Profits
6. Who Earns From a $4 Bottle of Water
7. The Real Breakdown of a $25 Restaurant Burger
8. Where the Money From a $200 Sneaker Goes
9. Who Gets Paid When You Stream a Song
10. The Hidden Slices of a $12 Airline Bag Fee

**Conceito ECO-B · "Price Time Machine" (o preço de uma coisa através dos séculos)**
Uma mercadoria só (sal, pimenta, pão, luz, um livro) e quanto ela custava em horas de trabalho em cada época, com uma linha do tempo fixa.
- Por que (dados): a "história do dinheiro inteira" virou clone; o recorte por **um item** aproveita o mesmo interesse sem bater de frente com 4 vídeos iguais. "Horas de trabalho" é uma unidade comparável que não depende de câmbio (julgamento).
- Identidade: uma ampulheta de "horas de trabalho" ao lado do item.
- Risco: baixo. Exige fontes de preços históricos (julgamento: é o mais trabalhoso de pesquisar).
- Ferramentas grátis: linha do tempo + ilustrações por época em Remotion.

Dez ideias:
1. How Many Hours of Work a Loaf of Bread Cost, 1300 to Today
2. Salt: From Worth Its Weight in Wages to Nearly Free
3. The Price of Light: Candles to LEDs in Hours of Work
4. What a Book Cost Before and After the Printing Press
5. Black Pepper's Price Collapse, Explained
6. How Much Work a Pair of Shoes Cost Across 500 Years
7. The Price of Sugar From Luxury to Everywhere
8. What a Bicycle Cost in 1895 vs Today
9. How Many Hours to Buy a Shirt, Spinning Wheel to Fast Fashion
10. The Cost of Sending a Letter, From Couriers to Email

**Conceito ECO-C · "Every Level of Money" (POV × finanças, só como sistema)**
Usa a escada em 2ª pessoa do POV para mostrar como um **sistema** financeiro funciona em cada degrau. Mostra o que muda nas regras, taxas e acesso, nunca "o que você deve comprar".
- Por que (dados): o "Your Life at Every Level of Credit Score" deu 57,5x e o "A Day in the Life of a Quiet Millionaire" 49,6x, os dois no Bille Finance. O POV é o formato com mais pequenos crescendo.
- **Contra (fato):** o Bille Finance está em queda (momentum 0,44) e a escada de níveis satura no POV. É o conceito mais arriscado dos três.
- Identidade: o mesmo personagem desenhado sobe e desce a escada; nunca um especialista com rosto.
- Risco: médio (julgamento). Tema financeiro + 2ª pessoa pode soar como conselho; exige aviso e linguagem descritiva.
- Ferramentas grátis: iguais às do POV.

Dez ideias:
1. Your Life at Every Level of Bank Account Fees
2. Every Level of Airline Loyalty, From Economy to Private Jet
3. Your Life at Every Tax Bracket in 1950 vs Today
4. Every Level of Credit Card, From Prepaid to the Black Card
5. Your Life at Every Level of Rent vs Own
6. Every Level of Health Insurance Plan, Explained
7. Your Life at Every Level of Student Debt
8. Every Level of Phone Plan and What You Actually Pay For
9. Your Life Climbing Every Level of a Corporate Ladder's Pay
10. Every Level of Retirement Account, How the Rules Change

---

## Comparação dos 9 conceitos (julgamento, com base nos dados acima)

Escala de 1 a 5. Os números são julgamento meu, não medidos.

| Conceito | Evidência de demanda | Saturação (5 = livre) | Custo com ferramentas grátis (5 = barato) | Risco de política (5 = baixo) | Diferenciação | Nota |
|---|---|---|---|---|---|---|
| POV-A One Shift | 4 | 4 | 4 | 5 | 4 | formato forte, tema pouco usado |
| POV-B Same Street | 3 | 5 | 4 | 5 | 5 | junta dois formatos validados; demanda menos provada |
| POV-C Fork in History | 4 | 4 | 4 | 4 | 4 | pedido nos comentários; cuidado com morte |
| SCI-A We Were Wrong | 4 | 4 | 4 | 5 | 5 | gancho comprovado; pesquisa pesada |
| SCI-B Every Kind Of | 5 | 2 | 5 | 5 | 3 | fórmula muito usada |
| SCI-C Cutaway 2D | 4 | 4 | 5 | 5 | 4 | leva o how-it-works para 2D |
| ECO-A The Receipt | 4 | 4 | 5 | 5 | 5 | segue o dinheiro do consumidor |
| ECO-B Price Time Machine | 3 | 4 | 4 | 5 | 4 | escapa do clone "história do dinheiro" |
| ECO-C Every Level of Money | 4 | 2 | 4 | 3 | 3 | canal de referência em queda |

**Leitura (julgamento, não decisão):**
- Os três conceitos com o melhor conjunto são **POV-A "One Shift"**, **SCI-A "We Were Wrong"** e **ECO-A "The Receipt"**. Todos têm risco baixo, cabem nas ferramentas grátis e fogem da fórmula que está saturando no próprio nicho.
- O contra-argumento mais forte: são **dobras** de fórmulas provadas, não fórmulas provadas em si. Nenhum dado mostra que "turno de trabalho", "erros da ciência" ou "recibo" já funcionaram como canal inteiro. Só um teste com vídeos reais mostra isso.

## Fato / inferência / julgamento
- **Fatos:** números de views, inscritos, momentum, idade, intervalo do RSS, fórmulas de título, trechos de transcrição e comentários, sinais nas descrições e regras oficiais. Tudo está em arquivo nesta pasta.
- **Inferências:** por que as pessoas clicam e ficam; o que está saturado; o que é pouco explorado.
- **Julgamentos:** os 9 conceitos, as 90 ideias, a tabela comparativa, os riscos e os custos.

## Limitações
- Comentários: 3 vídeos, 100 comentários cada. A resposta do TubeLab traz cada comentário em dobro, e eu deduplico na leitura. **Comentário mostra interesse, não idade nem poder de compra.**
- O intervalo do RSS mistura Shorts e vídeos longos (são os últimos 15 uploads).
- 5 transcrições ao todo nos três nichos; o gancho de muitos outliers não foi lido.
- O título exato das ideias é julgamento. Antes de usar, vale passar pela skill yt-package (truncamento e duplicidade) e conferir no YouTube se já não existe um vídeo igual.
- Google Trends não foi rodado de novo nesta etapa; vale a direção da 1ª rodada (ciência subindo, POV e economia estáveis).
