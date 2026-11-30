# Teste da skill youtube-niche-finder-free · 30/11/2026 · inglês, long-form

Isto é um **teste da ferramenta**, não uma pesquisa de nicho completa. Usei 3 nichos pra exercitar o pipeline inteiro com dados reais. Pra escolher um nicho de verdade, rode a skill com o leque completo de queries (`references/seed-queries.md`).

- **Créditos TubeLab gastos:** 0. Só ferramentas grátis (`get_credits_balance`, `get_channel`, `get_video_transcript`). Nenhuma `search_*`.
- **Amostra:** 12 queries abertas (mês) + 11 queries focadas (ano, ordenadas por views e por relevância), 271 + 596 vídeos listados, 32 canais perfilados, 27 no tópico depois de olhar as miniaturas.
- **Não medido:** RPM, receita, AdSense (não são públicos), tendência no Google Trends (429 neste IP).

## Resultado

| Nicho (mercado + formato) | Veredito | Opp. | Demanda | Breakout | Abertura | Sinal de $ | Facilidade |
|---|---|---|---|---|---|---|---|
| Histórias animadas de sobrevivência / what-if (2D simples, "Day 1 vs Day 30") | VALIDATED | 76 | 72 | 100 | 100 | 37 🔴 | 60 |
| "Entire history of X in N minutes", mapas animados | PROMISING (só 2 de 10 canais apareceram na busca por relevância) | 80 | 59 | 100 | 100 | 60 | 80 |
| Reconstruções 3D de acidentes reais | PROMISING (demanda 37: mediana típica de 13 mil views) | 72 | 37 | 100 | 100 | 70 | 40 |

VALIDATED quer dizer que a tração aparece em vários canais. Não quer dizer "entre". O nicho de sobrevivência tem tração forte e sinal de dinheiro fraco.

## Provas (canal · título · views · múltiplo sobre os vizinhos)

**Sobrevivência / what-if**
- One Year Inside (42,4 mil inscritos) · "Trapped In Walmart After Closing 1 Year (Full Story)" · 4,6 mi · 77x
- Nobody Gets In (74,4 mil) · "Zombie Outbreak: 30 Days Locked Inside a Supermarket" · 4,9 mi · 18x
- IfYou Films (9,5 mil) · "Zombie Outbreak: What If YOU Were Patient Zero? (Full Story)" · 2,4 mi · 81x
- Ressalva: 4 dos 9 canais estão **murchando** (os 10 vídeos mais novos fazem menos da metade dos 10 anteriores). Os "pequenos crescendo" têm semanas de vida (primeiro upload entre out. e nov. de 2026), então o crescimento vem só do alcance e ainda não tem histórico. O estilo sugere público jovem (julgamento meu, não medido), com risco de classificação como conteúdo infantil. Nenhum meio de monetização além de anúncios apareceu, só merch em 1 de 9 canais.

**História em N minutos**
- Genius History (49,4 mil) · "The ENTIRE History of Iran in 11 Minutes" · 1 mi · 12x
- The Entire War (9,2 mil) · "The ENTIRE History of the Vietnam War in 17 Minutes" · 925 mil · 39x
- Animated History (109 mil) · "The ENTIRE History of Germany in 32 Minutes [NO AI]" · 842 mil · 5,8x
- Ressalva: várias miniaturas vencedoras parecem geradas por IA, e os concorrentes já usam "[NO AI]" como diferencial. Nenhum sinal de monetização fora de anúncios nas descrições lidas.

**Reconstruções 3D de acidentes**
- Fault Lines Official (11,1 mil) · "The Florida Learjet Crash Reconstructed in 3D: The Last 60 Seconds" · 1,9 mi · 106x
- 3DCrash (32,5 mil) · "3D Reconstruction of Ayrton Senna's Fatal Crash." · 1,7 mi · 250x
- Taking Off (284 mil) · "What They Got WRONG About the Learjet Crash" · 2,6 mi · 15x
- TALEYE (4,4 mil) · "The Last 77 Seconds of the Florida Learjet 60…" · 4,4 mi. Esse ficou **fora** da conta de abertura e não conta como crescendo: mediana de 935 views, um único vídeo carrega o canal.
- Gancho (transcrição real do TALEYE): áudio real do controle de tráfego aéreo como abertura fria → "77 seconds, nine people on board. What really happened inside that cockpit?" → declaração de fontes ("No cause has been determined").
- Sinais de dinheiro mais variados: Taking Off tem patrocínio, afiliados e newsletter. Produção cara (3D + pesquisa no NTSB).

## O que o teste mudou na skill
1. Vídeos com menos de 14 dias saem do cálculo de outliers. Antes, vídeos de 2 dias inflavam os múltiplos.
2. "Um hit carrega o canal" (CV > 1,5 e um só outlier de 3x) não conta como crescimento.
3. Mediana de pelo menos 1 mil views pra contar como "entrando no nicho" (regra do niche-validator).
4. Canal **murchando** (momentum < 0,5) não conta como crescendo. Se mais da metade estiver assim, o veredito é AVOID.
5. Abertura = a menor entre a fórmula do TubeLab (média) e a mesma fórmula usando a mediana.
6. VALIDATED agora exige demanda ≥ 50, abertura ≥ 50 e 3+ canais achados também por relevância, o que neutraliza o viés de sobrevivência.

## Limites encontrados
- Neste IP de nuvem, páginas individuais de vídeo deram "Sign in to confirm you're not a bot" em 10 de ~96 leituras. Buscas e listagens funcionaram. Não usei cookies. A alternativa grátis é o `get_video` do TubeLab.
- O Google Trends respondeu uma vez e depois deu 429. De uma conexão residencial costuma funcionar.
- O perfil usa os 60 vídeos longos mais recentes de cada canal; os sinais de monetização vêm de 3 descrições por canal. Datas exatas só com `--dates` ou com a leitura do TubeLab.

Arquivos desta rodada: `month.json`, `year*.json`, `rel*.json`, `prof*.json`, `money*.json`, `niches/`, `thumbs/`, `scores.txt`, `scores.json`.
