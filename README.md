# Lizzie

> Documento gerado com IA (Claude).

Ferramenta de escrita da Cosmogonia. Aqui ficam a prosa (contos e capítulos) e as ferramentas que a produzem. O canon fica no vault `cosmogonia` (wiki), que a Lizzie só consulta.

## Fluxo

1. **Pesquisa de estilo**: um autor ou obra de referência vira um perfil em `perfis/`, organizado por eixos narrativos (pessoa, quem narra, distância, momento da narração, interlocutor, tom, ritmo). Serve de inspiração, não de cópia.
2. **Guia**: `guia/` registra o estilo e a narrativa da Cosmogonia, compostos a partir dos perfis e decididos pelo Pedro.
3. **Conto**: uma cena decidida em chat vira um conto em `contos/<era>/`, escrito no guia, com o commit do vault usado como canon e uma seção de liberdades tomadas.
4. **Reescrita**: troca eixos de estilo de um texto mantendo os fatos, e junta contos num capítulo em `capitulos/`.
5. **Propostas pro vault**: liberdades aprovadas na releitura vão pra `propostas-vault.md`. Quem registra no vault é o Pedro, ou o Claude com o aval dele.

## Estrutura

| Pasta | Conteúdo |
| --- | --- |
| `perfis/` | Perfis de estilo por autor ou obra, no formato pra IA (`_modelo.md`) |
| `guia/` | Estilo e narrativa da Cosmogonia (em definição) e texto das notas de wiki |
| `contos/` | Contos por era |
| `capitulos/` | Capítulos montados a partir dos contos |
| `docs/` | Decisões do projeto |
| `scripts/` | Lint e preparo do vault |
| `propostas-vault.md` | Entradas sugeridas pro vault |

## Ferramentas

| Onde | O que faz |
| --- | --- |
| `CLAUDE.md` | Regras fixas que o Claude carrega em toda sessão |
| `.claude/skills/conto/` | Escreve um conto a partir de uma cena |
| `.claude/skills/releitura/` | Aplica o feedback de releitura e propõe regras pro guia de estilo |
| `.claude/skills/reescrita/` | Reescreve um conto com outro estilo mantendo os fatos, ou junta contos num capítulo |
| `.claude/skills/wiki/` | Escreve, reorganiza ou atualiza uma nota do vault ou uma página de lore publicada no Claude, encaixando informação nova no lugar certo |
| `.claude/agents/canon.md` | Lê o vault e devolve um resumo do canon da cena; confere o conto pronto |
| `scripts/lint.py` | Checagens automáticas do conto (roedores, grafias, travessão, frontmatter, palavras) |
| `scripts/wiki.py` | Confere se uma nota reescrita perdeu medida, link ou imagem, e aponta onde uma nota está empilhada |
| `scripts/contradicoes.py` | Lista as contradições marcadas no vault, pra revisar com o Pedro |
| `.claude/settings.json` | Roda o lint sozinho antes de cada commit do Claude (pra commit manual: `git config core.hooksPath .githooks`) |
| `scripts/vault.sh` | Baixa ou atualiza o vault pra leitura e mostra o commit usado |

## Estado

- Perfis iniciais: Percy Jackson, Heróis do Olimpo, O Hobbit.
- Guia de narrativa v0 (narrador híbrido cronista + focal, ver D-006). Guia de estilo: pendente.
- Fichas de voz (rascunho): Peter, Sam, Alan, Lucia BB, Max. Cada uma tem um núcleo em `guia/vozes/` e a pesquisa em `guia/vozes/pesquisa/` (D-010).
- Contos (Era 4): "A coisa no sótão" (conto-piloto, relido), "Três golpes" (rascunho) e "Cento e um" (rascunho; continuação de "Três golpes", com a versão fechada das duas partes em `cento-e-um-fechado.md`).
- Skill de reescrita pronta, ainda sem uso. Nenhum capítulo montado.
