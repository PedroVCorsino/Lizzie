---
name: conto
description: Escreve um conto da Cosmogonia a partir de uma cena decidida em chat, seguindo o guia da Lizzie e o canon do vault cosmogonia (só leitura).
---
<!-- Gerado com IA (Claude). Formato para leitura por IA. -->

# Skill: conto

## Entrada
- Cena: o que acontece, decidido pelo Pedro em chat (ou link/trecho do chat).
- Opcional: era, personagens, tamanho.

## Passos
1. Ler `guia/narrativa.md`, `guia/estilo.md`, fichas em `guia/vozes/` dos personagens envolvidos e os perfis citados em `base:` do guia.
2. Clonar o vault `PedroVCorsino/cosmogonia` (shallow) **só pra leitura**. Nunca commitar nem dar push nele. Anotar o commit (`git rev-parse --short HEAD`).
3. Ler as notas do vault de todo personagem, artefato e lugar da cena (`Personagens/`, `Artefatos/`, `Locais/`, `Eras/`), incluindo seções "Em aberto" e avisos de notas antigas. Canon vigente = nota atual; "Em aberto" = não decidir.
4. Buscar os chats de origem quando citados (conversation_search) pra pegar o que foi decidido e ainda não está no vault. Decisão de chat não registrada no vault conta como canon, mas vai citada em `fontes.chats`.
5. Planejar seções e o modo de cada uma (cronista ou focal + quem é o focal).
6. Escrever. Não decidir nada que esteja "Em aberto"; contornar.
7. Listar em "Liberdades tomadas" todo detalhe inventado que não está no canon nem no chat (objeto, lugar, fala que implica fato, horário, relação).
8. Revisar com as checagens abaixo e corrigir antes de entregar.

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
status: rascunho
palavras: <contagem>
---
<texto>

## Liberdades tomadas
- <detalhe> — <por quê> — <nota do vault que seria afetada, se aprovada>

## Em aberto contornado
- <item em aberto do vault> — <como o conto evitou decidir>
```

## Checagens
- Todo fato do texto bate com a nota do vault ou com o chat de origem?
- Algum item "Em aberto" foi decidido sem querer?
- Algum spoiler de trama revelado pelo cronista?
- Troca de modo/focal só em quebra de seção?
- Modo focal sem comentário de narrador? Cronista sem deboche, sem tom paternal?
- Deboche vindo dos personagens? Tema mostrado, não enunciado? Sem moral no fim?
- Grafias canônicas dos nomes conforme o vault?
- Nenhuma palavra que nomeie roedores.
