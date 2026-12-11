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
| `guia/` | Estilo e narrativa da Cosmogonia (em definição) |
| `contos/` | Contos por era |
| `capitulos/` | Capítulos montados a partir dos contos |
| `docs/` | Decisões do projeto |
| `propostas-vault.md` | Entradas sugeridas pro vault |

## Estado

- Perfis iniciais: Percy Jackson, Heróis do Olimpo, O Hobbit.
- Guia de narrativa v0 (narrador híbrido cronista + focal, ver D-006). Guia de estilo: pendente. Fichas de voz (rascunho): Peter, Sam, Alan, Lucia BB, Max.
- Skill de conto: `skills/conto/SKILL.md`. Conto-piloto: `contos/era-4/2026-12-11-a-coisa-no-sotao.md`.
- Skill de reescrita e lint de estilo: ainda não começaram.
