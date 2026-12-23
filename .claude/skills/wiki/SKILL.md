---
name: wiki
description: Escreve, reorganiza ou atualiza uma nota de wiki da Cosmogonia (artefato, personagem, local, conceito) com texto humano e ordem coerente, encaixando informação nova no lugar certo em vez de empilhar. Usar quando o Pedro pedir pra criar, arrumar, reescrever ou acrescentar algo numa nota do vault.
---
<!-- Gerado com IA (Claude). Formato para leitura por IA. -->

# Skill: wiki

Muda como a nota conta, nunca o que é canon. Não inventar pra preencher buraco: buraco vira pergunta em "Em aberto".

## Modos
- **nova:** o Pedro decidiu coisas em chat e a nota não existe (ou está vazia).
- **reorganizar:** a nota existe e está empilhada.
- **encaixar:** entra informação nova numa nota que existe. Se ela já estiver empilhada, propor reorganizar junto.

## Passos
1. Ler `guia/wiki.md`. Achar o vault (`../cosmogonia`, ou `scripts/vault.sh` se não houver clone). Com clone, atualizar com `git pull --ff-only`. **Não rodar `scripts/vault.sh` com edição pendente no vault: ele faz `reset --hard`.**
2. Ler a nota inteira, crua. Aqui não serve briefing do agente `canon`: o texto é a matéria-prima. Ler das notas linkadas só o trecho que toca esta e ver quem aponta pra ela (`grep -rn '\[\[<Nota>' --include=*.md`). Poder ou habilidade: ler antes `Poderes/README.md` do vault.
3. Se tocar Lucky Lucy ou a origem das Lucys, parar e perguntar ao Pedro.
4. Fazer o inventário, fora da nota: cada fato numa linha, com a data se houver. Marcar:
   - **repetido:** dito em mais de um lugar. Fica o melhor lugar.
   - **superado:** a própria nota diz que outro o substituiu. Vai pro Histórico.
   - **conflito:** dois trechos não batem e nenhum diz que substitui o outro. Não escolher em silêncio. Se um for mais recente, usar esse no texto e avisar o Pedro; sem data, `[!warning]` junto do trecho.
   - **em aberto:** continua em aberto.
5. Montar a ordem das seções (só títulos) e pôr cada fato do inventário numa delas. Fato sem lugar = rever a ordem.
6. Escrever a nota inteira a partir do inventário, não remendando a antiga. No modo encaixar, reescrever só as seções afetadas e o Resumo se preciso.
   - Manter frontmatter, aliases, embeds, wikilinks, medidas, hex e blocos de código exatos.
   - Título de seção que outra nota aponta (`[[Nota#Seção]]`) não muda sem acertar o link lá; ver Saída.
7. Rodar `python3 scripts/wiki.py <antiga> <nova> --vault <pasta>`. Cada item sumido ou novo precisa de explicação (superado, repetido); sem explicação, corrigir. O script não pega sentido: depois dele, passar o inventário linha a linha contra a nota nova.
8. Passar as checagens do fim de `guia/wiki.md`. Ler a nota em voz de leitor, do começo ao fim, e reescrever o que soar ficha preenchida.

## Saída
- **encaixar** e **nova**, com fato que o Pedro decidiu: commit direto na `main` do vault (D-007), se nada que valia foi apagado.
- **reorganizar**, ou qualquer mudança que tire conteúdo ou renomeie seção: rascunho primeiro. Não salvar cópia da nota nos repos (duplicaria o canon): em projeto, `/mnt/project-files/wiki/<nota>.md`; fora dele, mostrar no chat. Só gravar no vault depois do aval. Antes de gravar, ver se a nota mudou no vault desde o rascunho e incorporar.
- Commit no vault em PT-BR, uma nota por commit. A mensagem diz o que mudou de lugar ou entrou.

## Pro Pedro (linguagem humana, curto)
- A ordem nova em uma linha e o motivo.
- O que saiu do texto e pra onde foi.
- Conflitos achados, cada um com opções.
- Não listar o que ficou igual.
