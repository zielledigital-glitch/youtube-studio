# Etapa 3 · Histórias, terror, mistério e história imersiva · 30/11/2026

Esta etapa continua a [rodada completa](../2026-11-30-full/RELATORIO.md) e a [inteligência competitiva](../2026-11-30-ci/RELATORIO-CI.md). Não há conceito escolhido, canal criado nem vídeo produzido. Gastei 0 crédito do TubeLab e não chamei nenhuma ferramenta `search_*`.

Rótulos usados no texto:
- **Fato:** número ou citação de arquivo salvo nesta pasta.
- **Inferência:** o que deduzo desses fatos.
- **Julgamento:** opinião minha, com o motivo.
- **Aposta:** ideia criativa sem dado que a sustente.

## 1. Resumo

- **Fato · `score_niche.py`, vídeo longo:**
  - **Fork / sobrevivência "what if": VALIDATED, oportunidade 79.** 17 canais, 5 pequenos crescendo, 6 em queda.
  - **Terror animado: VALIDATED, oportunidade 76.** 24 canais, 8 pequenos crescendo, 1 em queda, 4 acima de 1M de inscritos.
  - Mistérios fictícios: PROMISING 76. Faltam canais: são 7, o mínimo para validar é 8.
  - One Shift / vida no passado: PROMISING 76. A demanda ficou em 45, abaixo do mínimo de 50.
  - Finais inesperados: PROMISING 51. Demanda 13, a mediana dos canais é de 2.400 views.
- **Fato · Shorts:** nenhum dos cinco foi validado. Terror e Fork deram **CROWDED** (openness 6 e 12, nenhum canal pequeno crescendo). Mistério deu PROMISING 60. Os demais não têm canais suficientes.
- **Cuidado com o Fork (fato + inferência):** a validação vem quase toda do "what if" **ficcional** (zumbi, bunker, "infinite IQ"), não da decisão **histórica**. Os canais só de sobrevivência histórica são poucos:
  - Survive History, mediana 261K
  - Paint Professor, 66K
  - K12, 36K
  - POVThruTime, 3,2K e crescendo
- **Formato novo achado (fato):** "rules horror", a lista de regras de um lugar estranho. Exemplos: [Lullorin](https://www.youtube.com/channel/UCdgIMUacfx6cyAGD8miZesw), pequeno e crescendo, com mediana de 218K; "If Your Mom Ever Says Goodnight to You Twice... LOCK YOUR DOOR", 3,7M na busca; Mr. Creeps; YūreiTales.
- **Alerta (fato · comentários + julgamento):** no gênero HFY ("humanity, f*** yeah"), as histórias de sci-fi com IA lidas por voz sintética são muito criticadas. No outlier lido (TerraFury Legends, "The Human Marine Was Sent to an Alien Officer Academy…"), os comentários reclamam da pronúncia errada de "bow" pela voz de IA, dos furos de roteiro, do "AI slop". Um deles diz que as histórias são "copied and recycled on different channels". Marquei esse formato como **risco alto de política** e não o coloquei como conceito.
- **Ranking geral (julgamento, seção 7):** o top 10 mistura conceitos anteriores e novos. Entre as suas favoritas, **Fork in History** ficou em 2º e **One Shift** em 9º. Terror psicológico e Mistérios fictícios ficaram em 21º e 22º, porque custam mais, rendem menos para anunciante e são menos originais. Finais inesperados ficou em 38º: é o que tem menos dados a favor.

## 2. Regras oficiais (detalhes em [POLICY-HORROR.md](POLICY-HORROR.md) e [../2026-11-30-ci/POLICY.md](../2026-11-30-ci/POLICY.md))

- **Violência ficcional e animada.**
  - Não é removida quando o contexto mostra que é ficção: "Generally, we do not remove dramatized violence when the content or metadata lets us know that the content is fictional."
  - Animação é tratada diferente de atores reais.
  - Pode ter restrição de idade se tiver cenas gráficas: tortura, desmembramento, decapitação.
- **Anúncios.**
  - Monetiza normal: "Dramatized content depicting non-graphic violence".
  - Monetiza com limite: "dramatized content displaying severe and shocking injuries".
  - Sem anúncio: violência "ultra graphic", e "Highly shocking content where the whole purpose of the video is to shock viewers."
- **Crianças.** Desenho com cara de infantil e tema adulto é exatamente o que a política de segurança infantil remove ou restringe ("Use of adult horror characters", cartoons with "violence, sex, death"). O criador é quem define o público: "Do not rely on our systems to set your audience for you."
- **IA e conteúdo inautêntico (etapa anterior).**
  - Não monetiza: "AI-generated content made with generic or unoriginal templates giving the impression of mass production".
  - Monetiza: "using AI to visualize a unique character and narrative you invented."
  - O aviso de IA é obrigatório só para conteúdo realista.
- **YPP:** mudanças anunciadas a partir de 01/02/2027, sem detalhes publicados.

**O que isso muda nos conceitos (inferência):** terror que funciona com **medo e tensão** monetiza melhor que terror que funciona com **sangue**. Os conceitos abaixo evitam sangue explícito, thumbnail chocante e estilo infantil.

## 3. O que foi coletado

| Coleta | Volume | Arquivo |
|---|---|---|
| Buscas: 30 queries (EN, PT e ES) × 4 janelas (mês/views, ano/views, ano/relevância, mês/curtos) + 6 queries extras | ~2.500 vídeos | `raw/*.json` |
| Canais novos perfilados (vídeo longo com datas + aba Shorts) | 39 | `prof/new_long_all.json`, `prof/short_all.json` |
| Canais pontuados por conceito (novos + rodadas anteriores) | 73 nos 6 grupos | `groups.json`, `niches/` |
| Datas de outliers (yt-dlp; RSS quando bloqueado) | 85 de 163 datados | `outliers_dated.json` |
| Intervalo entre uploads (RSS público) | 67 canais | `raw/rss.json` |
| Comentários (TubeLab, grátis) | 5 vídeos, ~80 únicos cada | `tubelab/comments_*.json` (o do HFY foi lido na tela, não salvo) |
| Thumbnails | 51 (melhor outlier de cada canal) | `thumbs/sheet_small.png` |
| Regras oficiais | 4 páginas novas | `POLICY-HORROR.md` |

---

## 4. Os cinco conceitos favoritos: pesquisa

### 4.1 One Shift (um turno de trabalho em outra época)

| | Vídeo longo | Shorts |
|---|---|---|
| Veredito | PROMISING 76 (demanda 45 < 50) | dados insuficientes (2 canais) |
| Canais / pequenos crescendo / em queda | 14 / 4 / 4 | 2 |

- **Pequenos e crescendo (fato):**
  - [Grim Ledger](https://www.youtube.com/channel/UC0n45uOFmFbJyhmOvotyUHg): 2K inscritos, mediana de 54K, 0,5 mês de canal, vídeos de 66 min.
  - [Worlds Before Us](https://www.youtube.com/channel/UCXgYsaO70gBNGcmpGKnln1Q): 51K, mediana de 23K, publica a cada 2 dias.
  - [Axen](https://www.youtube.com/channel/UC_7R-sfi7bi8dkzmSlBdUVw): 66K, 7 meses, mediana de 12K.
  - [Folks of Yore](https://www.youtube.com/channel/UC10wjSicTht1rum3NF0H9WA): 21K, 51 curtidas a cada 1.000 views (o mais alto da amostra).
- **Virais por janela (fato, outliers datados):** 7 com 31 a 90 dias, 5 com 91 a 180, 8 com 181 a 365 e 13 sem data. Não achei nenhum com menos de 30 dias. Exemplos:
  - "What Did People in Ancient Greece Actually Do All Day?" (Ancient Life, 426K, 40,6x, 30/09/2026)
  - "Why You Wouldn't Survive a Night in a Medieval London Inn" (Worlds Before Us, 242K, 9,9x, 01/10/2026)
  - "What Did Ancient Humans Do all Day Before Jobs Existed?" (Axen, 3,4M, 117x)
- **Assuntos com demanda recorrente (fato, títulos):** "o que faziam o dia todo", "piores empregos da história" (Chat History, [NO AI]), "por que você não sobreviveria a…". Os comentários do Axen, os de maior curtida, falam do **trabalho de hoje**:
  - "So we had 290,000 years of freedom and somehow invented Monday meetings" (16 mil curtidas)
  - "Existing without needing to justify your existence through productivity hits hard"
- **Inferência:** o gancho que funciona é comparar a rotina do passado com a do espectador. "One Shift" pode fechar cada episódio com "o que esse trabalho virou hoje".
- **Saturado (fato):** "What did X do all day" já tem pelo menos 5 canais com o mesmo título (Ink Explainer, Axen, Zenn, Ancient Life, Basically Primitive). Ink Explainer, Basically Primitive e Ancient Life estão em queda.
- **Thumbnails (fato, visual):** boneco palito com 2 palavras ("NO JOBS", "FREE ALL DAY") ou cena histórica pintada com uma palavra só.
- **Duração e frequência (fato):** os canais pequenos fazem de 10 a 21 min, com uploads a cada 2 a 16 dias.
- **Monetização (fato):** afiliado no Grim Ledger e no Worlds Before Us; merch no Grim Ledger. Público de história adulta, tier medium (julgamento).
- **Produção com ferramentas grátis (julgamento): boa.** Imagens fixas com estilo travado, relógio e câmera em Remotion, voz Kokoro.

### 4.2 Fork in History (decisões e consequências)

| | Vídeo longo | Shorts |
|---|---|---|
| Veredito | **VALIDATED 79** | **CROWDED 42** (openness 12) |
| Canais / pequenos crescendo / em queda | 17 / 5 / 6 | 5 / 0 / 1 |

- **Pequenos e crescendo (fato):**
  - [Your Other Life](https://www.youtube.com/channel/UCZw9yuzRJV5itMb60or5bcg): 13K, mediana de 153K, vídeos de 30 min, upload a cada 3 dias.
  - [Galactic Highway](https://www.youtube.com/channel/UCyXAbzVT0HzkuhntnxaP1Ow): 100K.
  - [Kit vs The End](https://www.youtube.com/channel/UCND-rtZrbxwcyz4qA5Bppkg): 17K, 1,5 mês.
  - [POVThruTime](https://www.youtube.com/channel/UC4-XR31HUGhYBTmDLP8xx7w): 1K, histórico.
  - Zack Mils: 49K.
- **Virais recentes (fato):** é o grupo com mais outliers novos. São **8 com até 30 dias** e 9 com 31 a 90 dias. Exemplos:
  - "What If It Never Stopped Raining for 10 Years?" (1,4M, 13,3x, 12/11/2026)
  - "What If You Had Infinite IQ in a Doomsday Bunker?" (1,6M, 16,5x, 27/11/2026)
  - "I Survived 100 Days On A Zombie Cruise Ship" (1,4M, 45x, 24/10/2026)
- **Assuntos recorrentes (fato):** bunker, zumbi, clima extremo, "infinite IQ". No histórico: Napoleão, trincheiras, "could you survive".
- **Comentários (fato, zumbi no cruzeiro):**
  - "Why hasn't anyone grabbed or made weapons…"
  - "Why in Gods name didnt they look through the cargo…"
  - "This should be an indie RPG game"
- **Inferência:** o público quer **decidir** e criticar as decisões. Dar a escolha explícita (A/B) atende a isso.
- **Saturado (fato):** "what if" adolescente (crush, IQ) com cadência diária. 6 de 17 canais em queda (Nobody Gets In, Beanie Survives, IFNation, Jeremy Bearimy, IfYou Films, What If Effect).
- **Pouco explorado (inferência):** decisão **histórica real** com fonte. São poucos canais, e o "POV: You Enlist the Day After…" do POVThruTime ainda é pequeno.
- **Thumbnails (fato):** "Day 1 / Day 30", "Hour 1 / 10 years", barras de status ("AGE:14 STRENGTH:∞"), uma pergunta ("BEST BASE?").
- **Duração (fato):** de 9 a 30 min.
- **Monetização (fato):** Patreon no Paint Professor; quase nada visível nos outros.
- **Risco (julgamento): médio.** Morte em desastre real tem que ficar sem detalhe gráfico.
- **Produção (julgamento): boa.** Cartões de escolha, mapas e imagens fixas.

### 4.3 Terror psicológico animado

| | Vídeo longo | Shorts |
|---|---|---|
| Veredito | **VALIDATED 76** | **CROWDED 47** (openness 6) |
| Canais / pequenos crescendo / em queda | 24 / 8 / 1 (4 com 1M+) | 10 / 0 / 0 |

- **Pequenos e crescendo (fato):**
  - [The Noctuary](https://www.youtube.com/channel/UCAVom224BJV4-Z39VcTF-yw): 43K, 4 meses, "MIMIC | A Short Horror Film", 3,7M.
  - [Lullorin](https://www.youtube.com/channel/UCdgIMUacfx6cyAGD8miZesw): 40K, rules horror.
  - [Kris Archives](https://www.youtube.com/channel/UCRH43LIp2jdbjXWjfiJ9kgg): 77K, analog horror.
  - StickBait: 9K, histórias de jinn.
  - Mik: 10K, ES, "LA FLACA", filme de terror animado em capítulos.
  - Noite Animada: 12K, PT.
  - Lunita Storytime: ES.
  - Father Time aparece com 1 vídeo longo só; a amostra é fraca.
- **Virais recentes (fato):** 5 com até 30 dias. Exemplos:
  - "She Sang at a Wedding for the Jinn Until Dawn" (StickBait, 2,2M, 28x, 21/11/2026)
  - "El Chavo Tiene Hambre (Terror Analógico)" (MomentoCreepy, 249K, 14,7x)
- **Formatos (fato):** compilações de "true horror stories animated" (os líderes), curta original, analog horror, regras, terror regional (jinn, folclore).
- **Comentários (fato, Thriller Teller):**
  - "I LOVE this narrator… Really missed her voice"
  - "I've been waiting for 2 years for more posts"
  - jumpscares citados com minutagem
- **Inferência:** a **voz do narrador** cria vínculo e comunidade. Narração sintética genérica disputa contra isso.
- **Saturado (fato):** compilações de "3 true … horror stories" (Mort, MJV, Broccoli e outros com mais de 1M) e Shorts de terror (CROWDED).
- **Risco de IP (fato):** analog horror sobre personagens com dono, como Cat in the Hat e Chavo del 8. **Não usar.**
- **Pouco explorado (inferência):** terror **original e serializado** com mundo próprio. Mik ("Capítulos 1 al 4") e Lullorin mostram o caminho, mas ainda pequenos.
- **Thumbnails (fato):** quase pretas, um rosto ou figura na sombra, pouco ou nenhum texto. Alguns usam marcas reais (Walmart, Starbucks), o que é risco.
- **Monetização (fato):** Patreon na The Noctuary, na Kris Archives e no Arandano 13. Tier low a medium (julgamento: anunciantes evitam gore; dá para escapar com tensão sem sangue).
- **Produção (julgamento): média.** Exige atmosfera e som bons. Imagens fixas escuras + desenho de som + Kokoro funcionam para regras e "found documents"; curta animado de verdade é caro.

### 4.4 Histórias com finais inesperados

| | Vídeo longo | Shorts |
|---|---|---|
| Veredito | PROMISING 51 (demanda 13, 7 canais) | dados insuficientes |

- **Fato:** os canais achados são minúsculos.
  - wisdom Tales animated: 1K, contos em domínio público como O. Henry e Saki.
  - Thousand Tales: 6K, lê contos de **Philip K. Dick e Ray Bradbury**, obras que ainda têm direitos (julgamento: risco de copyright).
  - Aura tales: drama de relacionamento com "revenge".
- **Inferência:** quase não há canal grande de **twist original animado**. A demanda pode ser baixa, ou o formato pode estar escondido em outros nichos (terror, sci-fi, "what if"). **Não está sustentado por dados.**
- **Comentários (fato, HFY):** "Excellent ending. As the story built, it held my attention tighter" e "Pity about the ending". O final pesa na avaliação.
- **Produção (julgamento): a mais barata** (narração + imagens fixas), mas é exatamente o padrão que a política de inautêntico vigia, se for feito em volume.

### 4.5 Mistérios fictícios

| | Vídeo longo | Shorts |
|---|---|---|
| Veredito | PROMISING 76 (7 canais < 8) | PROMISING 60 (6 canais, 1 pequeno crescendo) |

- **Pequenos e crescendo (fato):**
  - [Chase Liminal](https://www.youtube.com/channel/UCKOKtUXMTKpO9RlKfT7HwgA): 18K, "Poolrooms - The Snake Lady (Backrooms)", 2,3M.
  - Horrified: 7K, backrooms.
  - Serial Clips: 61K, 1 vídeo longo.
- **Fato:** líderes antigos de SCP (Dr Bob, 2M de inscritos, mediana de 99K). Liminal e backrooms são um universo coletivo, e não pertencem ao criador.
- **Comentários (fato, Poolrooms):**
  - minutagem ("1:40 I actually really like that. That the entrance just disappeared…")
  - "if it were me, i would have just stepped on it"
  - fobias citadas
- **Inferência:** o público comenta **momentos**, **o que faria** e **teorias**. Isso é material para comunidade.
- **Risco (fato + julgamento):** SCP e backrooms são universos de terceiros (SCP tem licença CC BY-SA, que exige crédito e mesma licença). Um mistério com mundo **próprio** evita isso.
- **ES (fato):** Custki ("En esta ciudad está prohibido cubrirse el rostro", 1,19M de inscritos, canal novo) e Gelo Stories ("In This Town, Without A Bunker... You Die"). As **"cidades com regras"** aparecem em espanhol.
- **Produção (julgamento): média.** Ambientes 3D (backrooms) não cabem no seu setup. Mistério em 2D ou fotografia ilustrada cabe.

### 4.6 Português e espanhol (fato + inferência)
- **Terror em ES:** Arandano 13 (153K, mediana de 257K, Patreon), Mik (capítulos), MomentoCreepy, Lunita Storytime. **Terror em PT:** Noite Animada. O terror em PT e ES tem canais pequenos crescendo.
- **"Cidades com regras" em ES:** Custki e Gelo Stories, multilíngues.
- Inferência: o terror e o mistério com regras viajam bem entre idiomas, e um conceito sem diálogo ou com narração dublada pode ir aos três mercados.

---

## 5. Trinta novos conceitos

Os campos estão resumidos e as notas da seção 7 são julgamento.
- **Base "dados"** = adjacente a um grupo pontuado nesta pasta.
- **"aposta"** = sem dado direto.

Todos assumem estilo adulto não infantil, sem sangue explícito, roteiro original e personagens próprios.

**N1 · Night Shift Logs** · *aposta, adjacente a One Shift + terror*
- **Premissa:** turnos noturnos de profissões antigas (faroleiro, telegrafista, guarda de necrotério vitoriano) em que algo inexplicável acontece. O diário de serviço é a estrutura.
- **Público:** adultos que gostam de história e de terror atmosférico.
- **Diferencial:** junta dois formatos com sinal (POV de trabalho + terror) sem usar sangue.
- **Visual:** páginas de diário amareladas, relógio de turno, paleta noturna por época.
- **Narrativa:** 2ª pessoa, hora a hora, com o diário revelando a verdade no fim.
- **Animação:** imagens fixas com parallax, luz animada e som.
- **Títulos:**
  - "Your Night Shift at a Lighthouse, 1885" (Seu turno da noite num farol, 1885)
  - "The Telegraph Operator Who Received a Message From No One" (O telegrafista que recebeu uma mensagem de ninguém)
  - "Night Watch at a Victorian Morgue" (Vigia noturna num necrotério vitoriano)
  - "The Last Train Signalman of Hollow Pass" (O último sinaleiro de Hollow Pass)
  - "Your Shift at the 1920s Switchboard: Line 7 Keeps Calling" (Seu turno na central telefônica dos anos 1920: a linha 7 não para de chamar)
- **Referências:** Worlds Before Us, Grim Ledger, The Noctuary.
- **Demanda:** One Shift PROMISING + terror VALIDATED (vídeo longo).
- **Viral:** médio-alto (julgamento).
- **Comercial:** baixo-médio.
- **Episódios:** centenas de profissões × épocas.
- **Comunidade:** pistas recorrentes entre turnos.
- **Ferramentas grátis:** boa.
- **Riscos:** é uma combinação não testada; exige som bom.

**N2 · Wrong Century** · *dados parciais (Fork VALIDATED; "you wouldn't survive" com outliers)*
- **Premissa:** você, com o celular sem bateria, acorda em outra época e precisa tomar 5 decisões para sobreviver 7 dias.
- **Público:** fãs de "what if" e de história.
- **Diferencial:** decisões com consequências históricas reais (preços, doenças, leis), mostradas num placar.
- **Visual:** cartão de decisão A/B e o "placar de sobrevivência".
- **Narrativa:** 2ª pessoa, com escolhas.
- **Animação:** 2D com cenários reutilizáveis.
- **Títulos:**
  - "You Wake Up in 1348 London. Day 1." (Você acorda em Londres, 1348. Dia 1.)
  - "Wrong Century: Surviving Ancient Rome With Modern Habits" (Século errado: sobrevivendo em Roma com hábitos modernos)
  - "You Have 7 Days in the Wild West. Choose." (Você tem 7 dias no Velho Oeste. Escolha.)
  - "Stranded in Edo Japan Without the Language" (Preso no Japão Edo sem falar a língua)
  - "Your First Week in a Victorian Factory Town" (Sua primeira semana numa cidade industrial vitoriana)
- **Referências:** Worlds Before Us ("Why You Wouldn't Survive a Night in a Medieval London Inn", 9,9x), K12, Survive History.
- **Viral:** médio-alto. **Comercial:** médio.
- **Episódios:** muitos. **Comunidade:** debate sobre as escolhas.
- **Ferramentas grátis:** boa.
- **Riscos:** a premissa "viagem no tempo" já é comum; a precisão histórica exige pesquisa.

**N3 · Halloway** · *aposta*
- **Premissa:** uma cidade fictícia, e cada episódio é um morador e uma anomalia. Ao fim da temporada as anomalias se ligam.
- **Público:** fãs de mistério serializado.
- **Diferencial:** universo próprio, com mapa da cidade que cresce a cada episódio.
- **Visual:** ilustração de cidade pequena americana dessaturada, com um mapa vivo.
- **Narrativa:** antologia conectada.
- **Animação:** 2D com cenários fixos.
- **Títulos:**
  - "Halloway: The Bakery That Opens at 3:33" (Halloway: a padaria que abre às 3h33)
  - "The House on Elm Street That Has No Back Door" (A casa da rua Elm que não tem porta dos fundos)
  - "Halloway's Mayor Has Been 47 for 60 Years" (O prefeito de Halloway tem 47 anos há 60 anos)
  - "Why Nobody in Halloway Owns a Mirror" (Por que ninguém em Halloway tem espelho)
  - "The Halloway Bus Has One Stop Too Many" (O ônibus de Halloway tem uma parada a mais)
- **Referências:** Custki/Gelo Stories ("cidades com regras", ES).
- **Demanda:** mistério PROMISING.
- **Viral:** médio. **Comercial:** baixo.
- **Episódios:** muitos. **Comunidade:** alta (teorias, mapa).
- **Ferramentas grátis:** média.
- **Riscos:** série exige constância; o primeiro vídeo precisa funcionar sozinho.

**N4 · Rules of the Place** · *dados parciais (Lullorin, Mr. Creeps, YūreiTales)*
- **Premissa:** cada episódio é a lista de regras de um emprego ou lugar estranho, e você descobre por que cada regra existe.
- **Público:** fãs de terror de tensão.
- **Diferencial:** regras **originais** com uma lógica interna que só se revela no fim.
- **Visual:** a folha de regras como objeto central, com riscos e manchas.
- **Narrativa:** 2ª pessoa, regra por regra.
- **Animação:** imagens fixas escuras + texto animado.
- **Títulos:**
  - "Rules for the Night Clerk at the Marigold Motel" (Regras para o recepcionista noturno do Motel Marigold)
  - "If the Elevator Stops on Floor 13, Do Not Get Out" (Se o elevador parar no 13º andar, não saia)
  - "Rules for Watching Your Grandmother's House" (Regras para cuidar da casa da sua avó)
  - "Rules for the Last Ferry of the Night" (Regras para a última balsa da noite)
  - "Lighthouse Rules, 1902" (Regras do farol, 1902)
- **Referências:** Lullorin ("If Your Mom Ever Says Goodnight to You Twice…", 3,7M).
- **Demanda:** Lullorin pequeno crescendo; terror VALIDATED.
- **Viral:** alto (julgamento). **Comercial:** baixo-médio.
- **Episódios:** muitos. **Comunidade:** fãs propõem regras.
- **Ferramentas grátis:** muito boa.
- **Riscos:** formato em alta, então pode saturar; evitar ambientes com cara de infantil.

**N5 · Letters From Tomorrow** · *aposta*
- **Premissa:** cada episódio é uma pessoa comum que recebe um objeto do próprio futuro (carta, foto, recibo). O fim muda tudo.
- **Público:** fãs de twist e sci-fi leve.
- **Diferencial:** o objeto do futuro como marca registrada; o final é sempre uma reinterpretação.
- **Visual:** o objeto em close no início e no fim.
- **Narrativa:** 3ª pessoa com virada.
- **Animação:** 2D simples.
- **Títulos:**
  - "The Man Who Received Letters From His Future Self" (O homem que recebia cartas do seu eu do futuro)
  - "A Receipt Dated Next Tuesday" (Um recibo datado da próxima terça)
  - "The Photo That Hadn't Been Taken Yet" (A foto que ainda não tinha sido tirada)
  - "She Found Her Own Missing-Person Poster" (Ela achou o próprio cartaz de desaparecida)
  - "A Voicemail From 2049" (Um recado de voz de 2049)
- **Referências:** nenhum canal grande achado.
- **Demanda:** twist PROMISING fraco.
- **Viral:** médio. **Comercial:** baixo.
- **Episódios:** muitos. **Comunidade:** teorias sobre o final.
- **Ferramentas grátis:** boa.
- **Riscos:** depende de roteiro forte; sem dados.

**N6 · The Last Archivist** · *aposta*
- **Premissa:** num futuro que apagou a história, uma arquivista lê em segredo arquivos proibidos, e cada arquivo é um episódio de **história real** contado como contrabando.
- **Público:** fãs de história + distopia.
- **Diferencial:** moldura ficcional fixa (personagem própria) sobre conteúdo educativo real; dá para fazer temporadas.
- **Visual:** a sala do arquivo como cenário fixo; os arquivos ganham estilo de documento.
- **Narrativa:** frame narrativo + documentário.
- **Animação:** 2D com cenário reutilizável.
- **Títulos:**
  - "File 001: The Day the Printing Press Was Forbidden" (Arquivo 001: o dia em que a prensa foi proibida)
  - "File 014: The Library of Alexandria" (Arquivo 014: a Biblioteca de Alexandria)
  - "File 022: A Lighthouse Keeper's Diary" (Arquivo 022: o diário de um faroleiro)
  - "File 031: The Year Without a Summer" (Arquivo 031: o ano sem verão)
  - "File 040: Why They Erased the Comet of 1910" (Arquivo 040: por que apagaram o cometa de 1910)
- **Referências:** a moldura não tem referência direta; o conteúdo segue POV e microdocumentários.
- **Demanda:** adjacente à história.
- **Viral:** médio. **Comercial:** médio.
- **Episódios:** muitos. **Comunidade:** o arco da arquivista.
- **Ferramentas grátis:** boa.
- **Riscos:** a moldura pode cansar se for longa.

**N7 · Silent Hours** · *aposta*
- **Premissa:** curtas de mistério **sem diálogo**, só imagem, música e som.
- **Público:** global, sem barreira de idioma.
- **Diferencial:** um só vídeo serve EN, PT e ES.
- **Visual:** silhuetas e luz forte.
- **Narrativa:** visual.
- **Animação:** 2D com movimento limitado.
- **Títulos:**
  - "The Lamp in the Window" (A lâmpada na janela)
  - "Platform 0" (Plataforma 0)
  - "The Last Passenger" (O último passageiro)
  - "Snow That Fell Upward" (A neve que caía para cima)
  - "The Clockmaker's Door" (A porta do relojoeiro)
- **Referências:** Crazy Taco Man ("dialogue-free", 649K, rodada 1).
- **Demanda:** não medida.
- **Viral:** médio. **Comercial:** baixo.
- **Episódios:** muitos. **Comunidade:** interpretação.
- **Ferramentas grátis:** média (precisa de mais animação).
- **Riscos:** sem narração, a retenção depende da imagem; é o mais difícil de fazer bem.

**N8 · Institute 47** · *aposta*
- **Premissa:** experimentos sociais **fictícios** num instituto sombrio, cada um ancorado num conceito real de psicologia (conformidade, obediência, efeito espectador), explicado ao final.
- **Público:** fãs de psicologia e suspense.
- **Diferencial:** ficção que ensina; o instituto e o diretor são personagens fixos.
- **Visual:** arquivos clínicos, salas brancas.
- **Narrativa:** relatório de experimento.
- **Animação:** 2D.
- **Títulos:**
  - "Experiment 12: The Room Where Everyone Agreed" (Experimento 12: a sala onde todos concordavam)
  - "Experiment 19: The Button Nobody Pressed" (Experimento 19: o botão que ninguém apertou)
  - "Experiment 3: Seven Days Without a Clock" (Experimento 3: sete dias sem relógio)
  - "Experiment 27: The Stranger Who Asked for Help" (Experimento 27: o estranho que pediu ajuda)
  - "Experiment 41: Who Gets the Last Seat?" (Experimento 41: quem fica com a última cadeira?)
- **Referências:** psicologia PROMISING na rodada 1 (PsychToons, Decoded Minds com "EVERY LEVEL OF…" 577x).
- **Viral:** médio-alto. **Comercial:** baixo-médio.
- **Episódios:** muitos. **Comunidade:** "o que você faria".
- **Ferramentas grátis:** boa.
- **Riscos:** não retratar experimentos reais como ficção nem o contrário; deixar claro o que é inventado.

**N9 · Thought Experiments as Stories** · *aposta*
- **Premissa:** experimentos mentais clássicos (navio de Teseu, bonde, caverna) contados como contos curtos com personagens.
- **Público:** adultos curiosos.
- **Diferencial:** filosofia sem aula.
- **Visual:** linha simples.
- **Narrativa:** conto + pergunta final.
- **Animação:** 2D mínima.
- **Títulos:**
  - "The Carpenter Who Replaced Every Plank" (O carpinteiro que trocou todas as tábuas)
  - "The Trolley Operator's Last Shift" (O último turno do operador do bonde)
  - "The Prisoner Who Loved the Shadows" (O prisioneiro que amava as sombras)
  - "The Machine That Offered Perfect Happiness" (A máquina que oferecia a felicidade perfeita)
  - "The Twin Who Woke Up on Mars" (O gêmeo que acordou em Marte)
- **Referências:** Sock Sensei (rodada 1); filosofia PROMISING.
- **Viral:** médio. **Comercial:** médio.
- **Episódios:** dezenas a centenas. **Comunidade:** debate.
- **Ferramentas grátis:** muito boa.
- **Riscos:** a demanda de filosofia é moderada (rodada 1).

**N10 · Phantom Islands** · *aposta*
- **Premissa:** ilhas, cidades e ruas que existiram só nos mapas (fato histórico real), com uma ficção curta de quem "viveu" lá.
- **Público:** fãs de mapas e mistério.
- **Diferencial:** real + ficção marcados com clareza.
- **Visual:** mapas antigos de domínio público.
- **Narrativa:** documentário + conto.
- **Animação:** mapas em Remotion.
- **Títulos:**
  - "Sandy Island: The Island That Was Never There" (Sandy Island: a ilha que nunca existiu)
  - "Hy-Brasil and the Fog That Hid It" (Hy-Brasil e a névoa que a escondia)
  - "Agloe, New York: A Town Invented to Catch Copycats" (Agloe, Nova York: uma cidade inventada para pegar copiadores)
  - "The Mountains of Kong" (As Montanhas de Kong)
  - "Frisland: An Island on Maps for 100 Years" (Frisland: uma ilha nos mapas por 100 anos)
- **Referências:** mapas VALIDATED na rodada 1.
- **Viral:** médio. **Comercial:** médio.
- **Episódios:** dezenas (o estoque de casos reais é limitado).
- **Ferramentas grátis:** muito boa.
- **Riscos:** o estoque acaba; tem que expandir para "lugares que mudaram de nome".

**N11 · Small Hours Radio** · *aposta*
- **Premissa:** uma rádio fictícia de madrugada; ouvintes ligam com histórias estranhas, e o locutor é o personagem fixo.
- **Público:** fãs de terror em áudio.
- **Diferencial:** formato de rádio, com animação mínima (onda sonora, cabine).
- **Visual:** a cabine da rádio e um mostrador.
- **Narrativa:** chamadas.
- **Animação:** quase nenhuma.
- **Títulos:**
  - "Caller 3: I Keep Hearing My Own Voice on the Line" (Ouvinte 3: eu escuto minha própria voz na linha)
  - "The Trucker Who Drove the Same Mile All Night" (O caminhoneiro que dirigiu a mesma milha a noite toda)
  - "A Caller From a Town That Isn't on the Map" (Uma ligação de uma cidade que não está no mapa)
  - "The Night Every Caller Said the Same Name" (A noite em que todos os ouvintes disseram o mesmo nome)
  - "Our Last Broadcast Before the Storm" (Nossa última transmissão antes da tempestade)
- **Referências:** comentários do Thriller Teller sobre a voz da narradora.
- **Viral:** médio. **Comercial:** baixo.
- **Episódios:** muitos. **Comunidade:** fãs mandam "ligações".
- **Ferramentas grátis:** excelente. Exige várias vozes Kokoro distintas.
- **Riscos:** áudio com pouca imagem pode ser lido como "baixo esforço" se repetitivo.

**N12 · Department of Afterlife Paperwork** · *aposta*
- **Premissa:** comédia adulta numa repartição da vida após a morte, com elenco fixo de funcionários.
- **Público:** adultos que gostam de comédia de escritório.
- **Diferencial:** personagens e piadas recorrentes.
- **Visual:** escritório cinza com detalhes absurdos.
- **Narrativa:** episódios de 8 a 12 min.
- **Animação:** 2D de personagem, o que é mais caro.
- **Títulos:**
  - "Form 27-B: Requesting a Second Life" (Formulário 27-B: pedido de segunda vida)
  - "The Ghost Who Filed a Complaint" (O fantasma que abriu uma reclamação)
  - "Intern Week at the Afterlife Office" (Semana dos estagiários no escritório do além)
  - "Lost Souls Department Is Hiring" (O departamento de almas perdidas está contratando)
  - "Audit Day: Someone Lived Twice" (Dia de auditoria: alguém viveu duas vezes)
- **Referências:** não achei comédia adulta animada pequena crescendo nesta amostra.
- **Viral:** médio. **Comercial:** médio.
- **Episódios:** muitos. **Comunidade:** alta (personagens).
- **Ferramentas grátis:** fraca (atuação de personagem).
- **Riscos:** comédia é difícil; não testado.

**N13 · Postcards From Deep Time** · *dados parciais (espaço/escala e sci-fi especulativo; Exard Flash Dream pequeno crescendo)*
- **Premissa:** cartões-postais da Terra em eras futuras (1.000, 1M, 100M de anos), com a ciência por trás.
- **Público:** fãs de ciência especulativa.
- **Diferencial:** cada era é um postal com remetente fictício.
- **Visual:** postal ilustrado.
- **Narrativa:** carta + explicação.
- **Animação:** 2D.
- **Títulos:**
  - "A Postcard From Earth, Year 1,000,000" (Um postal da Terra, ano 1.000.000)
  - "Greetings From the Last Glacier" (Saudações da última geleira)
  - "Wish You Were Here: Pangaea Ultima" (Queria que você estivesse aqui: Pangeia Última)
  - "A Postcard From the Day the Moon Drifted Away" (Um postal do dia em que a Lua se afastou)
  - "Visiting New York, 50,000 Years From Now" (Visitando Nova York daqui a 50.000 anos)
- **Viral:** médio. **Comercial:** médio.
- **Episódios:** dezenas a centenas.
- **Ferramentas grátis:** boa.
- **Riscos:** precisão científica.

**N14 · The World Where…** · *dados parciais ("what if" VALIDATED)*
- **Premissa:** realidades alternativas consistentes ("o mundo onde a eletricidade nunca foi descoberta"), com consequências encadeadas.
- **Público:** fãs de what-if.
- **Diferencial:** a mesma família acompanhada em cada mundo.
- **Visual:** a "árvore de divergência".
- **Narrativa:** 2ª e 3ª pessoa.
- **Animação:** 2D.
- **Títulos:**
  - "The World Where Electricity Was Never Discovered" (O mundo onde a eletricidade nunca foi descoberta)
  - "The World Where Rome Never Fell" (O mundo onde Roma nunca caiu)
  - "The World Where Nobody Can Lie" (O mundo onde ninguém consegue mentir)
  - "The World Where It's Always 1999" (O mundo onde é sempre 1999)
  - "The World Where Humans Hibernate" (O mundo onde os humanos hibernam)
- **Referências:** Your Other Life, IFNation.
- **Viral:** alto. **Comercial:** médio.
- **Episódios:** muitos.
- **Ferramentas grátis:** boa.
- **Riscos:** o espaço "what if" tem 6 de 17 canais em queda.

**N15 · Lost & Found Office** · *aposta*
- **Premissa:** mistério aconchegante (cozy). Uma funcionária de achados e perdidos devolve objetos e desvenda a história de cada um.
- **Público:** quem quer mistério sem medo.
- **Diferencial:** o contraponto ao terror; personagem fixa e carismática.
- **Visual:** aquarela quente.
- **Animação:** 2D.
- **Títulos:**
  - "The Umbrella Left Every Rainy Tuesday" (O guarda-chuva esquecido toda terça chuvosa)
  - "A Ring With Two Names Inside" (Um anel com dois nomes por dentro)
  - "The Suitcase Nobody Came Back For" (A mala que ninguém voltou para buscar)
  - "A Child's Drawing Addressed to 1987" (Um desenho de criança endereçado a 1987)
  - "The Key That Opened Nothing" (A chave que não abria nada)
- **Demanda:** não medida.
- **Viral:** baixo-médio. **Comercial:** baixo-médio.
- **Comunidade:** alta.
- **Ferramentas grátis:** média.
- **Riscos:** o estilo aquarela pode parecer infantil; tem que ser marcado como público geral.

**N16 · The Inheritance** · *aposta*
- **Premissa:** temporada sobre uma família. Cada episódio é um objeto herdado que revela um segredo, e o último fecha o arco.
- **Diferencial:** história serializada com recompensa para quem assiste tudo.
- **Títulos:**
  - "Episode 1: Grandfather's Locked Drawer" (Episódio 1: a gaveta trancada do avô)
  - "The Recipe Book With a Missing Page" (O livro de receitas com uma página faltando)
  - "The Watch That Stopped in 1962" (O relógio que parou em 1962)
  - "Letters Hidden in the Piano" (Cartas escondidas no piano)
  - "The Will Had Two Versions" (O testamento tinha duas versões)
- **Viral:** médio. **Comercial:** baixo.
- **Comunidade:** alta.
- **Ferramentas grátis:** média.
- **Riscos:** espectador novo precisa entrar no meio da série.

**N17 · Machine Diaries** · *aposta*
- **Premissa:** máquinas narram os humanos: um elevador, um satélite, uma sonda. Sci-fi com virada.
- **Diferencial:** narrador não humano fixo por temporada.
- **Títulos:**
  - "Diary of a Satellite That Watched One House for 30 Years" (Diário de um satélite que observou uma casa por 30 anos)
  - "The Elevator's Log: Floor 13 Requests" (O registro do elevador: pedidos para o 13º andar)
  - "A Voyager Probe Writes Home" (Uma sonda Voyager escreve para casa)
  - "The Vending Machine That Knew Everyone's Secrets" (A máquina de lanches que sabia os segredos de todos)
  - "Last Entry of a Lighthouse Automation System" (Último registro do sistema automático de um farol)
- **Viral:** médio. **Comercial:** baixo.
- **Ferramentas grátis:** boa.
- **Riscos:** narrador robótico + voz sintética pode soar "slop"; precisa de escrita afiada.

**N18 · The Night Ferry** · *aposta*
- **Premissa:** uma balsa noturna entre mundos; cada passageiro conta a sua história, e o barqueiro é o personagem fixo.
- **Diferencial:** moldura de antologia (como uma série de TV clássica), com universo próprio.
- **Títulos:**
  - "The Passenger With No Shadow" (O passageiro sem sombra)
  - "She Bought a Ticket for Yesterday" (Ela comprou uma passagem para ontem)
  - "The Ferryman's Rule Number One" (A regra número um do barqueiro)
  - "A Crossing That Took Forty Years" (Uma travessia que durou quarenta anos)
  - "The Child Who Knew the Ferryman's Name" (A criança que sabia o nome do barqueiro)
- **Viral:** médio. **Comercial:** baixo.
- **Marca:** forte.
- **Ferramentas grátis:** média.
- **Riscos:** sem dados.

**N19 · Museum After Hours** · *aposta*
- **Premissa:** à noite, cada peça de um museu fictício conta a sua história real (objeto histórico).
- **Diferencial:** um guarda-noturno fixo.
- **Títulos:**
  - "The Roman Coin That Paid for a Betrayal" (A moeda romana que pagou uma traição)
  - "A Samurai Helmet Remembers Its Last Battle" (Um elmo samurai lembra a última batalha)
  - "The Viking Comb's Story" (A história do pente viking)
  - "The Typewriter That Wrote a Confession" (A máquina de escrever que redigiu uma confissão)
  - "The Pocket Watch From the Titanic's Engine Room" (O relógio de bolso da casa de máquinas do Titanic)
- **Viral:** médio. **Comercial:** médio.
- **Ferramentas grátis:** média.
- **Riscos:** cuidar da precisão histórica.

**N20 · Small Dilemmas** · *aposta*
- **Premissa:** Shorts e vídeos curtos de dilemas morais cotidianos, com o resultado do que aconteceu.
- **Diferencial:** primeiro Shorts.
- **Títulos:**
  - "You Find $500. Nobody Saw." (Você acha 500 dólares. Ninguém viu.)
  - "Your Friend's Secret Could Save a Stranger" (O segredo do seu amigo pode salvar um desconhecido)
  - "The Wrong Name on the Award" (O nome errado no prêmio)
  - "Two Job Offers, One Lie" (Duas ofertas de emprego, uma mentira)
  - "The Neighbor's Dog Is Starving" (O cachorro do vizinho está passando fome)
- **Viral:** médio-alto (julgamento). **Comercial:** baixo (Shorts).
- **Ferramentas grátis:** excelente.
- **Riscos:** Shorts CROWDED nos grupos vizinhos; formato fácil de copiar.

**N21 · Dead Reckoning** · *aposta*
- **Premissa:** mistérios marítimos fictícios (navios fantasma, faróis, tripulações desaparecidas).
- **Títulos:**
  - "The Ship That Arrived With Its Dinner Still Warm" (O navio que chegou com o jantar ainda quente)
  - "The Lighthouse That Signaled the Wrong Year" (O farol que sinalizava o ano errado)
  - "Log of the Margarethe, Day 41" (Diário de bordo do Margarethe, dia 41)
  - "The Crew Member Nobody Hired" (O tripulante que ninguém contratou)
  - "Fog Bank 7" (Banco de névoa 7)
- **Demanda:** adjacente a mistério e terror.
- **Viral:** médio. **Comercial:** baixo.
- **Ferramentas grátis:** média.
- **Riscos:** a fronteira com casos reais tem que ser clara.

**N22 · The End Was Near** · *dados parciais (POV + "what if"; História VALIDATED na rodada 1)*
- **Premissa:** como pessoas reais viveram "fins do mundo" que não aconteceram (cometa Halley 1910, Y2K, Bug do Milênio, eclipses), em POV.
- **Títulos:**
  - "May 1910: Selling Comet Pills to Survive Halley's Tail" (Maio de 1910: vendendo pílulas anti-cometa para sobreviver à cauda do Halley)
  - "The Night of December 31, 1999" (A noite de 31 de dezembro de 1999)
  - "The Great Disappointment of 1844" (A Grande Decepção de 1844)
  - "London, 1524: The Flood That Never Came" (Londres, 1524: a enchente que nunca veio)
  - "The Eclipse That Stopped a War" (O eclipse que parou uma guerra)
- **Viral:** médio. **Comercial:** médio.
- **Ferramentas grátis:** boa.
- **Riscos:** o estoque de casos é finito, mas grande.

**N23 · Signal From Kepler** · *aposta*
- **Premissa:** série de terror espacial; uma tripulação recebe sinais impossíveis, com episódios conectados.
- **Títulos:**
  - "Day 112: The Signal Repeats Our Names" (Dia 112: o sinal repete nossos nomes)
  - "The Airlock Opened From the Outside" (A eclusa abriu por fora)
  - "Crew Member 6 Was Never Assigned" (O tripulante 6 nunca foi designado)
  - "We Found Our Ship, Already Wrecked" (Achamos nossa nave, já destruída)
  - "Final Transmission" (Transmissão final)
- **Viral:** médio. **Comercial:** baixo.
- **Marca:** alta.
- **Ferramentas grátis:** média.
- **Riscos:** sci-fi de IA (HFY) está saturado com crítica de qualidade; precisa ser claramente superior.

**N24 · Gods of Small Things** · *aposta*
- **Premissa:** fábulas para adultos sobre "deuses" de objetos cotidianos (do guarda-chuva perdido, do último ônibus).
- **Títulos:**
  - "The God of Lost Umbrellas" (O deus dos guarda-chuvas perdidos)
  - "The Goddess of the Last Bus Home" (A deusa do último ônibus para casa)
  - "The God Who Guards Unsent Letters" (O deus que guarda as cartas não enviadas)
  - "The Spirit of the Broken Elevator" (O espírito do elevador quebrado)
  - "The Patron Saint of Unfinished Coffee" (O santo padroeiro do café pela metade)
- **Viral:** médio. **Comercial:** baixo.
- **Originalidade:** alta.
- **Ferramentas grátis:** média.
- **Riscos:** tom difícil de acertar; sem dados.

**N25 · Atlas of Folk Fears** · *dados parciais (terror regional: StickBait/jinn 28x, MomentoCreepy, Noite Animada)*
- **Premissa:** contos **originais** de folk horror inspirados em tradições regionais de domínio público, com versões EN, PT e ES.
- **Diferencial:** folclore brasileiro e latino pouco visto em inglês (inferência).
- **Títulos:**
  - "The Night Rider of the Sertão" (O cavaleiro noturno do sertão)
  - "Never Whistle Near the Mangrove" (Nunca assobie perto do mangue)
  - "The Andes Bride Who Waits at Km 47" (A noiva dos Andes que espera no km 47)
  - "The Bell That Rings for the Drowned" (O sino que toca pelos afogados)
  - "The Pampas Light That Follows Travelers" (A luz dos pampas que segue os viajantes)
- **Viral:** médio. **Comercial:** baixo.
- **Ferramentas grátis:** boa.
- **Riscos:** respeito cultural; evitar estilo infantil (o folclore PT da rodada 1 era infantil).

**N26 · Tiny Apocalypses** · *aposta*
- **Premissa:** dramas de natureza em POV de animais (formigueiro na enchente, ninho na tempestade), com tensão real.
- **Títulos:**
  - "The Ant Colony and the Flood" (A colônia de formigas e a enchente)
  - "Last Bee of the Hive" (A última abelha da colmeia)
  - "The Salmon Who Turned Back" (O salmão que voltou atrás)
  - "Winter Comes to the Tide Pool" (O inverno chega à poça de maré)
  - "The Owl's Longest Night" (A noite mais longa da coruja)
- **Viral:** médio. **Comercial:** médio.
- **Ferramentas grátis:** média.
- **Riscos:** apelo infantil (animais) aumenta o risco de "made for kids"; o tom tem que ser adulto.

**N27 · Paper Kingdoms** · *aposta*
- **Premissa:** história contada em recorte de papel, sem diálogo, só legenda e música.
- **Títulos:**
  - "The Rise and Fall of Carthage in Paper" (A ascensão e queda de Cartago em papel)
  - "The Silk Road, Cut by Hand" (A Rota da Seda, recortada à mão)
  - "Mansa Musa's Journey" (A viagem de Mansa Musa)
  - "The Last Days of Pompeii" (Os últimos dias de Pompeia)
  - "The Voyage of the Endurance" (A viagem do Endurance)
- **Viral:** baixo-médio. **Comercial:** baixo-médio.
- **Ferramentas grátis:** boa (recorte 2D).
- **Riscos:** sem narração, a retenção é incerta.

**N28 · The Unreliable Detective** · *aposta*
- **Premissa:** série de mistério com um detetive sem memória. Cada episódio traz pistas, e o público tenta resolver antes do episódio seguinte (pistas na descrição).
- **Títulos:**
  - "Case 1: I Woke Up Holding a Train Ticket" (Caso 1: acordei segurando uma passagem de trem)
  - "Case 2: The Witness Who Was Me" (Caso 2: a testemunha que era eu)
  - "Case 3: Three Clocks, Three Times" (Caso 3: três relógios, três horas)
  - "Case 4: My Own Handwriting" (Caso 4: minha própria letra)
  - "Case 5: The Solution" (Caso 5: a solução)
- **Comunidade:** muito alta (teorias). **Viral:** médio.
- **Ferramentas grátis:** média.
- **Riscos:** complexidade; sem dados.

**N29 · Second Chance Room** · *aposta*
- **Premissa:** suspense psicológico; uma pessoa revive a única decisão que mudaria a vida dela, e o final revela o custo.
- **Títulos:**
  - "She Got One Chance to Not Answer the Phone" (Ela teve uma chance de não atender o telefone)
  - "The Room Where You Relive One Minute" (A sala onde você revive um minuto)
  - "He Chose the Other Door" (Ele escolheu a outra porta)
  - "One Word He Never Said" (Uma palavra que ele nunca disse)
  - "The Second Chance Had a Price" (A segunda chance tinha um preço)
- **Viral:** médio. **Comercial:** baixo.
- **Ferramentas grátis:** boa.
- **Riscos:** sem dados.

**N30 · The Apprentice of Every Trade** · *aposta (One Shift com personagem fixo)*
- **Premissa:** um aprendiz atemporal que, a cada episódio, aprende um ofício em outra época e outro lugar, com um mestre diferente.
- **Diferencial:** personagem próprio que cresce; temporadas por era.
- **Títulos:**
  - "The Apprentice Learns Glassblowing in Venice, 1491" (O aprendiz aprende a soprar vidro em Veneza, 1491)
  - "Apprenticed to a Samurai Swordsmith" (Aprendiz de um ferreiro de espadas samurai)
  - "A Week With an Egyptian Embalmer" (Uma semana com um embalsamador egípcio)
  - "Learning to Map the Stars in Baghdad's House of Wisdom" (Aprendendo a mapear as estrelas na Casa da Sabedoria de Bagdá)
  - "The Apprentice Builds a Cathedral Arch" (O aprendiz constrói um arco de catedral)
- **Viral:** médio. **Comercial:** médio.
- **Marca:** alta.
- **Ferramentas grátis:** média (personagem consistente nas imagens é o desafio).
- **Riscos:** consistência visual do personagem com ChatGPT Images é o ponto técnico a testar.

---

## 6. Vinte ideias por favorita

### One Shift
1. Your Shift as a Lighthouse Keeper, 1885 (Seu turno como faroleiro, 1885)
2. One Day as a Roman Aqueduct Inspector (Um dia como inspetor de aqueduto romano)
3. Your Shift as a 1900s Switchboard Operator (Seu turno como telefonista dos anos 1900)
4. One Night as a Victorian Lamplighter (Uma noite como acendedor de lampiões vitoriano)
5. Your Shift on a 1920s Ice-Delivery Wagon (Seu turno numa carroça de entrega de gelo dos anos 1920)
6. One Day as a Medieval Bridge Toll Keeper (Um dia como cobrador de pedágio de ponte medieval)
7. Your Shift Copying Books in a 1200s Monastery (Seu turno copiando livros num mosteiro do século XIII)
8. One Day as a Gold-Rush Assayer, 1849 (Um dia como avaliador de ouro na corrida de 1849)
9. Your Shift as a Ship's Cook on a 1700s Voyage (Seu turno como cozinheiro de navio no século XVIII)
10. One Day as a Pony Express Rider (Um dia como cavaleiro do Pony Express)
11. Your Shift as a Bletchley Park Clerk (Seu turno como escriturário em Bletchley Park)
12. One Day as an Ottoman Coffeehouse Keeper (Um dia como dono de café otomano)
13. Your Shift as a Rat Catcher in 1850 London (Seu turno como caçador de ratos em Londres, 1850)
14. One Day as a Silk Road Caravan Guide (Um dia como guia de caravana na Rota da Seda)
15. Your Shift in a 1950s Drive-In Projection Booth (Seu turno na cabine de projeção de um drive-in dos anos 1950)
16. One Day as an Aztec Market Judge (Um dia como juiz de mercado asteca)
17. Your Shift as a Coal Mine Canary Keeper (Seu turno como cuidador dos canários da mina de carvão)
18. One Day as a Renaissance Paint Grinder (Um dia como moedor de tintas no Renascimento)
19. Your Shift as a 1930s Radio Sound-Effects Artist (Seu turno como sonoplasta de rádio dos anos 1930)
20. One Day as a Viking Ship's Navigator (Um dia como navegador de navio viking)

### Fork in History
1. Pompeii, August 79: Stay or Run? (Pompeia, agosto de 79: ficar ou fugir?)
2. You're on the Titanic's Deck at 1:40 a.m.: Three Choices (Você está no convés do Titanic à 1h40: três escolhas)
3. London, 1666: The Fire Reaches Your Street (Londres, 1666: o fogo chega à sua rua)
4. You're a Peasant When the Plague Arrives (Você é camponês quando a peste chega)
5. Oregon Trail, 1848: Every Decision That Kept People Alive (Oregon Trail, 1848: cada decisão que manteve as pessoas vivas)
6. You're a Sailor on Magellan's Voyage (Você é marinheiro na viagem de Magalhães)
7. Paris, 1789: The Revolution Starts at Your Door (Paris, 1789: a revolução começa na sua porta)
8. Klondike, 1897: Do You Cross the Chilkoot Pass? (Klondike, 1897: você atravessa o Chilkoot Pass?)
9. Shackleton's Crew: Stay With the Ship or Walk? (Tripulação de Shackleton: ficar com o navio ou caminhar?)
10. Ellis Island, 1907: The Inspector Calls Your Name (Ellis Island, 1907: o inspetor chama seu nome)
11. The Year Without a Summer, 1816: Plant or Leave? (O ano sem verão, 1816: plantar ou partir?)
12. You're a Scribe When Alexandria's Library Burns (Você é escriba quando a Biblioteca de Alexandria pega fogo)
13. Donner Pass, 1846: Take the Shortcut? (Donner Pass, 1846: pegar o atalho?)
14. You're on the Mayflower: The Water Runs Low (Você está no Mayflower: a água está acabando)
15. Krakatoa, 1883: The Sky Turns Red (Krakatoa, 1883: o céu fica vermelho)
16. The Great Molasses Flood: Boston, 1919 (A Grande Enchente de Melaço: Boston, 1919)
17. You're a Merchant When the Spanish Flu Arrives (Você é comerciante quando chega a gripe espanhola)
18. Chernobyl Night Shift: The Alarm Sounds (Turno da noite em Chernobyl: o alarme soa)
19. You're a Sentinel on Hadrian's Wall (Você é sentinela na Muralha de Adriano)
20. Dust Bowl, 1935: Stay on the Farm or Go West? (Dust Bowl, 1935: ficar na fazenda ou ir para o oeste?)

### Terror psicológico animado
1. The Town Where Nobody Sleeps (A cidade onde ninguém dorme)
2. My Neighbor Waves at 3:07 Every Night (Meu vizinho acena às 3h07 toda noite)
3. The House Repeats What You Said Yesterday (A casa repete o que você disse ontem)
4. Someone Is Living in the Photos (Alguém está morando nas fotos)
5. The Night Shift Nurse Who Counts Seven Patients (A enfermeira da noite que conta sete pacientes)
6. Every Mirror Is One Second Late (Todo espelho está um segundo atrasado)
7. The Road Home Got Longer Every Night (O caminho de casa ficava mais longo a cada noite)
8. We Moved Into a House With a Room We Never Built (Mudamos para uma casa com um cômodo que nunca construímos)
9. The Babysitting Job Had One Rule (O trabalho de babá tinha uma regra)
10. My Smart Speaker Started Answering Questions I Didn't Ask (Minha caixa inteligente começou a responder perguntas que eu não fiz)
11. The Last Customer at the 24-Hour Laundromat (O último cliente da lavanderia 24 horas)
12. The Hiker Who Kept Finding His Own Campsite (O trilheiro que continuava encontrando o próprio acampamento)
13. Nobody Remembers My Sister (Ninguém se lembra da minha irmã)
14. The Snow Plow Driver's Last Route (A última rota do motorista do limpa-neve)
15. The Apartment Has One More Floor at Night (O prédio tem um andar a mais à noite)
16. The Voice Message From My Own Phone Number (A mensagem de voz do meu próprio número)
17. The Hotel Where Checkout Never Comes (O hotel onde o check-out nunca chega)
18. The Lighthouse Light Turned Inward (A luz do farol se virou para dentro)
19. My Reflection Stopped Blinking (Meu reflexo parou de piscar)
20. The Parking Garage Level Nobody Can Find (O andar do estacionamento que ninguém encontra)

### Histórias com finais inesperados
1. The Man Who Received Letters From His Future Self (O homem que recebia cartas do seu eu do futuro)
2. The Perfect Neighbor (O vizinho perfeito)
3. She Kept Winning the Same Lottery Number (Ela continuava ganhando com o mesmo número na loteria)
4. The Detective's Last Case Was His Own (O último caso do detetive era o dele mesmo)
5. The Village That Voted to Forget (A vila que votou para esquecer)
6. The Old Man Who Fed the Pigeons Was Waiting for Someone (O velho que alimentava os pombos estava esperando alguém)
7. A Stranger Paid for Everyone's Coffee for a Year (Um estranho pagou o café de todos por um ano)
8. The Clockmaker Who Sold Extra Minutes (O relojoeiro que vendia minutos extras)
9. The Pilot Who Landed in the Wrong Decade (O piloto que pousou na década errada)
10. Two Strangers Shared One Umbrella for 30 Years (Dois estranhos dividiram um guarda-chuva por 30 anos)
11. The Interview That Lasted 40 Years (A entrevista que durou 40 anos)
12. The Painter Who Only Painted One Window (O pintor que só pintava uma janela)
13. The Last Human Customer Service Agent (O último atendente humano)
14. The Boy Who Returned Every Library Book Late, on Purpose (O menino que devolvia todo livro atrasado, de propósito)
15. The Town Where Everyone Got the Same Dream (A cidade onde todos tiveram o mesmo sonho)
16. The Wedding Photographer Who Was Never in Any Photo (O fotógrafo de casamentos que nunca aparecia nas fotos)
17. The Note Left in Every Rental Car (O bilhete deixado em todo carro alugado)
18. The Soldier Who Kept Fighting a War That Ended (O soldado que continuava lutando uma guerra que já tinha acabado)
19. The Inventor Who Built a Machine to Undo One Day (O inventor que construiu uma máquina para desfazer um dia)
20. The Last Letter in the Dead Letter Office (A última carta na seção de cartas extraviadas)

### Mistérios fictícios
1. The Elevator That Had a 13th Floor (O elevador que tinha um 13º andar)
2. The Bus Stop That Only Appears in Fog (O ponto de ônibus que só aparece na neblina)
3. The Library Book Nobody Ever Checked Out (O livro da biblioteca que ninguém nunca pegou emprestado)
4. The Town That Disappears Every Leap Year (A cidade que desaparece todo ano bissexto)
5. A Radio Station Broadcasting From 1961 (Uma rádio transmitindo de 1961)
6. The Road Sign That Points to a Different Town Each Day (A placa que aponta para uma cidade diferente a cada dia)
7. The Room Behind the Vending Machine (O cômodo atrás da máquina de lanches)
8. The Island That Moves One Mile a Year (A ilha que se move uma milha por ano)
9. The Train Car Nobody Boards (O vagão em que ninguém embarca)
10. The Shop That Sells Things You Lost (A loja que vende o que você perdeu)
11. A Staircase That Has One Step Too Many (Uma escada que tem um degrau a mais)
12. The Subway Station Closed in 1904, Still Lit (A estação de metrô fechada em 1904, ainda acesa)
13. The Map That Updates Itself (O mapa que se atualiza sozinho)
14. The Diner Where It's Always Tuesday (A lanchonete onde é sempre terça-feira)
15. The Phone Booth That Calls the Past (A cabine telefônica que liga para o passado)
16. The Forest Path That Loops Back Changed (A trilha na floresta que volta ao início, mudada)
17. The Motel With a Room 0 (O motel com um quarto 0)
18. The Lake That Reflects a Different Sky (O lago que reflete outro céu)
19. The Clocktower That Strikes Thirteen (A torre do relógio que bate treze vezes)
20. The Postbox That Delivers Letters Back to Their Writers (A caixa de correio que devolve as cartas a quem as escreveu)

---

## 7. Ranking geral (42 conceitos)

A tabela completa está em [ranking.md](ranking.md). Fórmula e notas estão em `concepts_scores.tsv`, e são **julgamento**: só a coluna "Evidência" vem diretamente dos vereditos do `score_niche.py`.

| # | Conceito | Origem | Base | Geral |
|---|---|---|---|---|
| 1 | The Receipt | etapa CI | dados parciais | 75 |
| 2 | **Fork in History** | favorita | dados | 72 |
| 3 | Every Kind Of | etapa CI | dados | 72 |
| 4 | Same Street, 1,000 Years | etapa CI | dados parciais | 72 |
| 5 | Cutaway 2D | etapa CI | dados parciais | 72 |
| 6 | Night Shift Logs | novo | aposta | 72 |
| 7 | Wrong Century | novo | dados parciais | 72 |
| 8 | The Last Archivist | novo | aposta | 72 |
| 9 | **One Shift** | favorita | dados parciais | 70 |
| 10 | We Were Wrong | etapa CI | dados parciais | 70 |
| 21 | **Terror psicológico animado** | favorita | dados | 62 |
| 22 | **Mistérios fictícios** | favorita | dados parciais | 62 |
| 38 | **Histórias com finais inesperados** | favorita | aposta | 55 |

Há muitos empates entre 70 e 72: a diferença entre eles é pequena e depende dos pesos.

**Destaques (julgamento; empates desfeitos pela nota geral):**
- **10 com maior potencial geral:** The Receipt · Fork in History · Every Kind Of · Same Street · Cutaway 2D · Night Shift Logs · Wrong Century · The Last Archivist · One Shift · We Were Wrong.
- **5 de viralização** (nota 4; há outros empatados com 4, como Rules of the Place, Institute 47, Small Dilemmas, Terror e Mistério): Fork in History · Every Kind Of · Night Shift Logs · Wrong Century · The World Where….
- **5 comerciais:** The Receipt · Cutaway 2D · Every Level of Money · Fork in History · Every Kind Of.
- **5 mais baratos:** The Receipt · Every Kind Of · Thought Experiments as Stories · Small Hours Radio · Small Dilemmas.
- **5 mais originais:** Same Street, 1,000 Years · Night Shift Logs · The Last Archivist · The Apprentice of Every Trade · Phantom Islands.
- **5 com mais potencial de marca de entretenimento:** The Last Archivist · The Apprentice of Every Trade · Halloway · Signal From Kepler · Department of Afterlife Paperwork.

Leitura honesta: o critério "marca" favorece séries e universos, que são justamente os que **não têm dado**. O critério "evidência" favorece formatos provados, que são os **menos originais**. Não existe conceito que ganhe em tudo.

## 8. Os três que eu testaria primeiro (julgamento, não decisão)

1. **Fork in History / Wrong Century** (as duas variantes como um conceito só: decisões em 2ª pessoa com consequências históricas reais).
   - O formato vizinho é o único da etapa com **VALIDATED** e virais recentes (8 outliers com até 30 dias).
   - A variante histórica escapa do "what if" adolescente que está em queda.
   - A produção cabe nas ferramentas grátis.
2. **Night Shift Logs** (One Shift + terror psicológico).
   - É a aposta que junta duas das suas favoritas com os dois sinais mais fortes de vídeo longo (POV/história e terror VALIDATED).
   - Usa tensão sem sangue, e por isso fica do lado bom das regras de anunciantes.
   - Tem cara de marca (o diário de serviço).
   - **Não é validado:** é uma combinação.
3. **Rules of the Place** ou **The Last Archivist**, conforme o que você quiser medir:
   - Rules tem sinal de mercado (Lullorin pequeno crescendo) e é muito barato.
   - Archivist é a maior aposta de marca com conteúdo educativo (melhor para anunciante).
   - Um testa viralização, o outro testa marca.

O teste que eu sugiro, sem produzir nada ainda: escrever o roteiro de 1 episódio de cada e fazer um piloto técnico de 60 segundos com as ferramentas grátis. Isso mede custo real e qualidade **antes** de abrir canal.

## 9. Fato / inferência / julgamento
- **Fatos:** vereditos e números do `score_niche.py`; views, datas e médias; comentários citados; regras oficiais.
- **Inferências:** por que as pessoas clicam, ficam e comentam; o que está saturado; o que viaja entre idiomas.
- **Julgamentos:** os 30 conceitos, as 100 ideias, as notas do ranking, a recomendação.

## 10. Limitações
- As datas dos outliers cobrem 85 de 163: o YouTube bloqueou parte das leituras de vídeo, e o RSS só traz os 15 uploads mais recentes. As contagens por janela de 30, 90, 180 e 365 dias são **mínimas**, não totais.
- A busca do yt-dlp não isola Shorts de verdade. Os Shorts vêm da aba de Shorts dos canais achados por busca longa.
- Comentários de 5 vídeos; mostram interesse, **não idade nem renda**.
- Alguns canais "pequenos crescendo" têm 1 vídeo longo só (Father Time, Serial Clips), o que é amostra fraca.
- O conceito "Fork" foi pontuado com canais de "what if" ficcional + histórico; a parte só histórica é pequena.
- PT e ES tiveram 8 queries; as conclusões nesses idiomas são indicativas.
