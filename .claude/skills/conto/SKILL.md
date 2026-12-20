---
name: conto
description: Escreve um conto da Cosmogonia a partir de uma cena decidida em chat, seguindo o guia da Lizzie e o canon do vault cosmogonia (só leitura, via agente canon).
---
<!-- Gerado com IA (Claude). Formato para leitura por IA. -->

# Skill: conto

## Entrada
- Cena: o que acontece, decidido pelo Pedro em chat (ou link/trecho do chat).
- Opcional: era, personagens, tamanho.

## Passos
1. Ler `guia/narrativa.md`, `guia/estilo.md` e as fichas em `guia/vozes/` só dos personagens que falam ou são focais na cena. Ler o núcleo (`guia/vozes/<nome>.md`); não ler `guia/vozes/pesquisa/`. Não ler `perfis/`: o guia já decidiu o que pegar deles. Exceção: o Pedro pedir um eixo que o guia não cobre.
2. Chamar o agente `canon` (modo briefing) com a cena, os personagens, artefatos, lugares e a era. Ele lê o vault e devolve o commit (`canon:`), os fatos, os itens "Em aberto", os spoilers e as grafias. Escrever a partir do briefing; não carregar as notas cruas. Se o briefing vier com `PARAR`, perguntar ao Pedro antes de seguir.
3. Se faltar um detalhe no briefing durante a escrita, ler só a nota pontual (`scripts/vault.sh` imprime a pasta do vault). Neste fluxo o vault é **só leitura**: o conto nunca commita nele; o que for inventado vai em "Liberdades tomadas".
4. Buscar os chats de origem quando citados (conversation_search) pra pegar o que foi decidido e ainda não está no vault. Decisão de chat não registrada no vault conta como canon, mas vai citada em `fontes.chats`.
5. Planejar seções e o modo de cada uma (cronista ou focal + quem é o focal).
6. Escrever. Não decidir nada que esteja "Em aberto"; contornar.
7. Listar em "Liberdades tomadas" todo detalhe inventado que não está no canon nem no chat (objeto, lugar, fala que implica fato, horário, relação).
8. Rodar `python3 scripts/lint.py --fix <arquivo>`. Corrigir todo `[ERRO]`; avaliar cada `[AVISO]` (ex.: "você" em indireto livre do focal é permitido). O `--fix` atualiza `palavras:`.
9. Chamar o agente `canon` (modo conferência) com o caminho do conto e corrigir o que ele apontar.
10. Revisar com as checagens de julgamento abaixo e corrigir antes de entregar.

## Versões
- Nova versão de um conto (releitura): editar o arquivo no lugar com edição pontual e subir `versao:`. Não criar cópia `.vN.md`: o histórico fica no git (D-009). Protótipos antigos já existentes ficam como estão (D-008).
- Ajuste vindo de releitura: usar a skill `releitura`.

## Saída
Arquivo `contos/era-<n>/<aaaa-mm-dd>-<slug>.md`:
```
---
titulo:
era:
personagens: []      # nomes completos das notas do vault
artefatos: []
locais: []
fontes:
  vault: []          # caminhos das notas lidas
  chats: []          # títulos/links dos chats de origem
canon: <commit do vault>
guia: <versao do guia>
versao: 1
status: rascunho
palavras: <contagem>   # o lint --fix preenche
---
<texto>

## Liberdades tomadas
- <detalhe> — <por quê> — <nota do vault que seria afetada, se aprovada>

## Em aberto contornado
- <item em aberto do vault> — <como o conto evitou decidir>
```

## Checagens
O lint cobre: roedores, grafias canônicas, diálogo com travessão, "você" na narração, frontmatter e contagem de palavras. Abaixo, só o que pede julgamento.
- Os fatos vindos do chat de origem (o agente `canon` só confere o vault) batem?
- Algum spoiler de trama revelado pelo cronista?
- Troca de modo/focal só em quebra de seção?
- Na troca de focal, as primeiras linhas fixam quem, quando e onde? O novo focal já tinha nome antes?
- Ler o conto como quem não conhece a cena: algum salto (tempo, relação, conhecimento de personagem, desejo, desfecho) sem passagem em cena? Ver "Continuidade" em `guia/narrativa.md`.
- Modo focal sem comentário de narrador? Cronista sem deboche, sem tom paternal?
- Deboche vindo dos personagens? Tema mostrado, não enunciado? Sem moral no fim?
- Grafias canônicas de nomes que o lint não conhece (personagens, lugares novos) conforme o vault?
