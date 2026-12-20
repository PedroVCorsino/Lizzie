---
name: reescrita
description: Reescreve um conto da Lizzie trocando eixos de estilo sem mudar os fatos, ou junta contos num capítulo em capitulos/. Usar quando o Pedro pedir outra versão de estilo de um conto ou a montagem de um capítulo.
---
<!-- Gerado com IA (Claude). Formato para leitura por IA. -->

# Skill: reescrita

Dois modos. Nos dois, **os fatos não mudam**: nenhum fato novo, nenhum fato tirado, nenhum item "Em aberto" decidido. O que muda é como se conta.

## Modo 1: trocar eixos

### Entrada
- Conto de origem (caminho).
- Eixos a trocar, no vocabulário de `perfis/_modelo.md` (ex.: `distancia: proxima`, `tom: ...`, `rotacao_pov: ...`), ou um pedido em palavras que você traduz pra eixos e confirma com o Pedro antes de escrever.

### Passos
1. Ler o conto de origem, `perfis/_modelo.md` (só o vocabulário dos eixos pedidos) e o guia. Ler o perfil de referência só se o eixo pedido vier de um perfil que o guia não cobre.
2. Listar os fatos da cena antes de reescrever: quem está, o que acontece, em que ordem, o que cada um diz que implica fato, as liberdades já tomadas. Essa lista é o contrato.
3. Reescrever com os eixos novos. Exceções do guia que continuam valendo mesmo com eixo trocado: regras de diálogo, fala mental do Sam, roedores, segredos e spoilers. Se um eixo pedido bater com uma regra do guia (ex.: cronista falando com o leitor), avisar o Pedro em vez de quebrar a regra em silêncio.
4. Saída: arquivo novo ao lado do original, `contos/era-<n>/<slug>--<variante>.md` (variante curta: `1a-pessoa`, `cronista`, `focal-alan`). Frontmatter igual ao do original, mais:
   ```
   origem: <caminho do conto de origem> (versao <n>)
   eixos_trocados: {<eixo>: <valor>}
   status: rascunho
   ```
   "Liberdades tomadas" e "Em aberto contornado": copiar do original. Se a reescrita precisar de alguma liberdade nova, listar separado em "Liberdades novas da reescrita".
5. Rodar `python3 scripts/lint.py --fix <arquivo>`.
6. Conferir contra a lista do passo 2: algum fato mudou, sumiu ou apareceu? Corrigir.
7. Relatar ao Pedro: o que os eixos novos mudaram na leitura, onde funcionou e onde ficou pior. Opinião honesta.
- Se o Pedro preferir a variante, ela vira a versão nova do original por edição no lugar (D-009). Apagar o arquivo da variante depois disso precisa de aval.

## Modo 2: juntar contos em capítulo

### Entrada
- Contos (caminhos, na ordem). De preferência com `status: aprovado`; se algum não for, avisar o Pedro antes.

### Passos
1. Ler os contos e o guia (narrativa e estilo). Não reler fichas inteiras: só a seção de quem ganha texto novo de costura.
2. Checar continuidade entre os contos: era, horário, lugar, quem está presente, objetos (onde ficou a espada, quem estava machucado). Listar o que não bate e perguntar ao Pedro antes de resolver.
3. Se os contos citam commits de vault diferentes em `canon:`, chamar o agente `canon` (modo conferência) em cada um contra o vault atual e listar o que mudou.
4. Montar o capítulo:
   - Manter o texto dos contos. Mexer só onde a junção exige: repetição de abertura, apresentação que já foi feita no conto anterior, transição.
   - Costura nova: de preferência um parágrafo de cronista em quebra de seção (`---`), curto, conforme o guia (máximo uma antecipação no capítulo inteiro, não uma por conto).
   - Duas aberturas de cronista seguidas: deixar só uma.
5. Saída: `capitulos/era-<n>/<nn>-<slug>.md`:
   ```
   ---
   titulo:
   era:
   tipo: capitulo
   contos: [<caminhos, na ordem>]
   canon: <commit do vault mais recente usado>
   guia: <versao>
   status: rascunho
   palavras:
   ---
   <texto>

   ## Costura
   - <trecho novo ou mudado> — <por quê>

   ## Liberdades tomadas
   - <união das liberdades dos contos, sem repetir, mais as da costura>

   ## Em aberto contornado
   - <união dos itens dos contos>
   ```
6. Rodar `python3 scripts/lint.py --fix <arquivo>`.
7. Não mudar o status dos contos pra `absorvido` sozinho: só depois que o Pedro aprovar o capítulo.

## Checagens
- Algum fato mudou entre origem e reescrita (modo 1) ou entre contos e capítulo (modo 2)?
- Algum "Em aberto" foi decidido na costura?
- Troca de modo ou focal só em quebra de seção?
- O cronista da costura ficou curto, sóbrio e sem falar com o leitor?
