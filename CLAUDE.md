# CLAUDE.md — Lizzie

<!-- Gerado com IA (Claude). Formato para leitura por IA. Carregado em toda sessão: manter curto. -->

Ferramenta de escrita da Cosmogonia: cenas decididas em chat viram contos (`contos/era-<n>/`) e depois capítulos (`capitulos/`). Só Markdown, sem código de produto. O canon vive no vault `PedroVCorsino/cosmogonia`.

## Com o Pedro
- PT-BR casual, direto, sem preâmbulo nem resumo no fim. Feedback honesto, sem validação vazia.
- A história é dele: não decidir lore. Oferecer opções. Conversar e decidir antes de editar.
- Quando ele estiver narrando uma sequência, não interromper; perguntar no fim.
- `perfis/`, `guia/`, `.claude/` são escritos pra IA (D-005). Se ele perguntar o que dizem, relatar em linguagem humana, sem colar o arquivo. `README.md` e `docs/` são pra humano.

## Git
- Commit e push direto na `main` da Lizzie, sem perguntar (D-007). Mensagens em PT-BR descrevendo o conteúdo. Commits pequenos.
- Antes do push: `git fetch --depth=50 origin main` e rebase se a main andou.
- Deleção (arquivo, seção, conteúdo) e renomeação: pedir aval antes.
- Vault: o Claude pode commitar direto na `main` do vault (D-007, reconfirmado pelo Pedro em 2026-12-19); deleção lá também precisa de aval. Mas detalhe inventado num conto só vai pro vault depois de aprovado pelo Pedro, via `propostas-vault.md`. A skill de conto nunca escreve no vault, fora a marca de contradição (ver Canon).

## Canon
- Ler o vault, nunca responder de memória. Pra contos, usar o agente `canon` (`.claude/agents/canon.md`), que devolve um briefing curto em vez das notas cruas.
- "Em aberto" no vault não se decide: contorna e lista o contorno. Callout "Migrado de…" = conflito pendente, não canon. Entre notas conflitantes vale a mais recente.
- **Contradição** (dois trechos do canon que não batem e nenhum diz que substitui o outro): marcar na nota do vault com o callout de `guia/wiki.md` e avisar o Pedro (D-012). Marcar não decide nada, então não precisa de aval. Vale em qualquer trabalho, não só wiki. Se tocar segredo, só perguntar, sem marcar.
- Nunca gravar como canon o que o Pedro não decidiu. Inventado vai em "Liberdades tomadas".
- **Segredos:** se o assunto tocar Lucky Lucy ou a origem das Lucys, perguntar ao Pedro antes de escrever qualquer coisa.
- Grafias: Khaelith, Zenilith, Caelith, Umbryth, Chernabog, Gwargbeist, Gerald Ormivig Lake, Thalassia, Borealis, Etherealblade, sequoia (nunca "redwood"). "Lucia" sozinho = Lucia BB; Lucy Maximus, Lucy Lake e Lucy Iovis são pessoas distintas. Erro de digitação do Pedro não é renomeação.
- Sempre indicar a era.

## Onde está cada coisa
- Skills: `.claude/skills/conto` (escrever conto), `.claude/skills/releitura` (aplicar feedback e alimentar o guia), `.claude/skills/reescrita` (trocar eixos mantendo fatos; juntar contos em capítulo), `.claude/skills/wiki` (escrever, reorganizar ou atualizar nota do vault ou página de lore publicada no Claude).
- `guia/narrativa.md` (decidido em parte), `guia/estilo.md` (a fechar), `docs/decisoes.md` (D-001+).
- `guia/wiki.md`: ordem e texto das notas de wiki. Todo texto novo numa nota do vault segue ele: informação nova é encaixada, nunca empilhada no começo ou no fim.
- Fichas de voz: `guia/vozes/<nome>.md` é o núcleo, lido pra escrever. `guia/vozes/pesquisa/<nome>.md` guarda referências e análise: ler só ao criar ou revisar a ficha.
- `perfis/`: pesquisa de estilo. Não ler pra escrever conto; o guia já decidiu.
- Versões antigas `.vN.md` são protótipos (D-008): não apagar nem promover, não ler sem motivo. Versão nova = edição no lugar, histórico no git (D-009).

## Scripts
- `python3 scripts/lint.py --fix <conto>`: roedores, grafias, travessão, "você" na narração, frontmatter e contagem de palavras. `--todos` checa todos os contos vigentes.
- Hook: antes de todo `git commit`, `.claude/settings.json` roda o lint nos contos e capítulos do stage e bloqueia se houver `[ERRO]`. Fora do Claude Code: `git config core.hooksPath .githooks`.
- `python3 scripts/wiki.py <antiga> <nova> --vault <pasta>`: confere nota reescrita contra a antiga (medidas, links, imagens, seções apontadas por outras notas). Com uma nota só, aponta sinais de empilhamento.
- `python3 scripts/contradicoes.py <vault>`: lista as contradições marcadas, base da revisão periódica com o Pedro.
- `scripts/vault.sh`: clona ou reaproveita o vault e imprime o commit pra `canon:`. `--desde <hash>` lista notas que mudaram. Faz `reset --hard` no clone: não rodar com edição pendente no vault.
