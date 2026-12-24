# Decisões

> Documento gerado com IA (Claude).

## D-001 — Repositório próprio, vault como fonte de consulta

**Decisão:** a Lizzie vive em `PedroVCorsino/lizzie`. O vault `cosmogonia` continua sendo a wiki do canon, em formato de entrada, e funciona como cérebro da Lizzie.

**Por quê:** o vault e a prosa têm propósitos diferentes. Misturar os dois poluiria a wiki com texto narrativo e rascunho.

**Consequências:**
- O fluxo de leitura é vault → Lizzie.
- A Lizzie nunca escreve no vault. O que um conto inventa e for aprovado vira proposta em `propostas-vault.md`.
- **Confirmado pelo Pedro (2026-12-11):** clonar o vault só pra leitura, sem commit nem push, é liberado como regra fixa da Lizzie.

## D-002 — Perfis de estilo por eixos, como inspiração

**Decisão:** cada perfil descreve um estilo por eixos fixos (ver `perfis/_modelo.md`). O estilo da Cosmogonia é composto combinando eixos de perfis diferentes.

**Por quê:** "escrever como fulano" é vago e tende a virar cópia de superfície. Eixos separados deixam claro o que se está pegando de cada referência e permitem trocar um eixo sem mexer nos outros.

**Restrição:** o perfil guarda análise e passagens de demonstração originais. Não guarda trechos das obras. Trecho colado pra análise é usado e descartado.

## D-003 — Conto com snapshot do canon e liberdades explícitas

**Decisão:** todo conto registra no frontmatter o commit do vault usado (`canon`) e termina com a seção "Liberdades tomadas".

**Por quê:** o vault muda. O commit permite saber, na hora de reescrever, quais notas mudaram desde o conto. As liberdades impedem que um detalhe inventado vire canon sem a aprovação do Pedro.

**Status do conto:** `rascunho` → `relido` → `aprovado` → `absorvido` (entrou num capítulo).

## D-004 — POV e tempo: o perfil sugere, o guia decide

**Decisão:** POV e tempo verbal saem da pesquisa de estilo, mas a decisão final e as exceções ficam em `guia/narrativa.md`.

**Por quê:** mecânicas da Cosmogonia pesam na escolha. O checkpoint do Peter (sem memória das tentativas) e a troca de controle com o Sam funcionam de jeitos muito diferentes conforme a pessoa e a distância do narrador.

## D-005 — Documentos de consulta escritos pra IA

**Decisão:** perfis, guia e fichas de voz são escritos pra IA ler, não pra humano. Quando o Pedro quiser saber o conteúdo, pede ao Claude um relato.

**Formato:** eixos no frontmatter com vocabulário fechado (definido em `perfis/_modelo.md`), corpo em regras imperativas, checagens pro revisor e demonstração original. Sem prosa explicativa nem comparativos pra leitura humana; comparações saem do frontmatter.

**Limite:** otimizar é tirar explicação e deixar instrução direta, não abreviar ou comprimir texto. Abreviação e notação críptica pioram a leitura do modelo.

**Fora do escopo:** `README.md` e `docs/` continuam pra humano.

## D-006 — Narrador híbrido: cronista + focal

**Decisão (Pedro):** cenas com personagem de POV usam 3ª pessoa próxima com focal por cena (estilo Heróis do Olimpo). Cenas sem POV específico usam um cronista com persona, de fora do mundo (estilo O Hobbit). O deboche vem dos personagens, não do narrador.

**Consequências:** o cronista fica sóbrio e curto (moldura, transição, panorama); o humor mora no indireto livre e no diálogo. Troca de modo só em quebra de seção. Detalhes e convenções provisórias em `guia/narrativa.md`.

**Risco:** costura de tom entre os dois modos. Validado pelo Pedro no conto-piloto "A coisa no sótão" (2026-12-11): a troca funciona.

## D-007 — Commit direto nos repositórios

**Decisão (Pedro, 2026-12-11):** o Claude pode fazer commit e push direto no `main` da Lizzie e do vault `cosmogonia`, sem perguntar antes. **Exceção:** qualquer deleção (arquivo, nota, seção ou conteúdo removido) exige aval antes.

**Reconfirmado pelo Pedro (2026-12-19):** o commit direto no vault continua permitido.

**Atualiza D-001:** a Lizzie continua sem escrever no vault por conta própria a partir de conto; registrar no vault segue o fluxo de propostas aprovadas pelo Pedro, mas o commit não precisa de nova confirmação.

## D-008 — Contos-piloto são protótipos

**Decisão (Pedro, 2026-12-11):** as versões do conto "A coisa no sótão" (v1 e v2) ficam como protótipos até segunda ordem. Não apagar, não promover a `aprovado`.

**Status novo:** `prototipo` entra no ciclo do conto, fora da sequência `rascunho → relido → aprovado → absorvido`.

## D-009 — Versões novas ficam no histórico do git

**Decisão (Pedro, 2026-12-19):** daqui pra frente, uma versão nova de conto é a edição do próprio arquivo, com `versao:` incrementada no frontmatter. Não se cria mais cópia `.vN.md`.

**Por quê:** cada cópia repetia o conto inteiro, o que gastava tokens pra escrever e confundia buscas no repo. O git já guarda cada versão, e o commit de cada rodada de releitura diz o que mudou.

**Atualiza D-008:** os protótipos que já existem continuam onde estão, sem apagar nem promover.

## D-010 — Fichas de voz em núcleo e pesquisa; lint e agente de canon

**Decisão (Pedro, 2026-12-19):** pra gastar menos contexto por conto:
- Cada ficha de voz vira duas: o núcleo (`guia/vozes/<nome>.md`), que é lido pra escrever, e a pesquisa (`guia/vozes/pesquisa/<nome>.md`), com as tabelas de referências e a análise, consultada só quando a ficha é mexida.
- Checagens mecânicas (roedores, grafias, travessão, "você" na narração, frontmatter, palavras) passam pra `scripts/lint.py`.
- A leitura do vault pra um conto passa pro agente `canon` (`.claude/agents/canon.md`), que devolve um briefing curto e depois confere o conto pronto.
- A skill de conto não lê mais `perfis/` por padrão.
- `CLAUDE.md` na raiz carrega as regras fixas em toda sessão; as skills ficam em `.claude/skills/`.
- A skill `releitura` aplica o feedback com edição pontual e propõe, pro guia de estilo, o que for regra geral.

## D-011 — A Lizzie também escreve wiki

**Decisão (Pedro, 2026-12-23):** a Lizzie passa a escrever e reorganizar notas de wiki e de artefato, com texto coerente, humano e interessante. Informação nova entra na ordem que fizer sentido, em vez de ser empilhada no começo ou no fim.

**Como (proposta do Claude, a ajustar na releitura):**
- `guia/wiki.md` define a ordem por tipo de nota e o jeito do texto; a skill `wiki` faz o trabalho; `scripts/wiki.py` confere se algo se perdeu.
- A nota descreve como a coisa é hoje. Datas e "antes era" ficam num bloco Histórico recolhido, no fim.
- Reorganizar uma nota existente passa por rascunho e aval antes de ir pro vault, porque mexe em conteúdo que já está lá. Acréscimo decidido pelo Pedro segue a D-007.

**Atualiza D-001:** o texto da wiki continua morando só no vault. A Lizzie não guarda cópia de nota.

## D-012 — Contradição fica marcada e é revisada periodicamente

**Decisão (Pedro, 2026-12-23):** quando a Lizzie achar uma contradição no canon, ela registra com uma marcação, avisa e revisa com ele de tempos em tempos.

**Como:** a marca é um aviso "Contradição" na própria nota do vault, junto do trecho, com as versões e a origem de cada uma. `scripts/contradicoes.py` junta todas. A revisão é semanal (frequência sugerida pelo Claude), com no máximo 5 por vez.

**Por quê na nota:** uma lista separada ficaria velha assim que o vault mudasse, e quem lê a nota precisa saber que aquele trecho está em disputa.
