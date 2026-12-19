---
name: releitura
description: Aplica o feedback de releitura do Pedro num conto da Lizzie com edição pontual, sobe a versão e separa o que é regra geral (vai pro guia ou ficha) do que vale só pro conto.
---
<!-- Gerado com IA (Claude). Formato para leitura por IA. -->

# Skill: releitura

## Entrada
- Conto (caminho) e o feedback do Pedro: trechos, comentários, aprovações e rejeições.

## Passos
1. Ler o conto e só as seções do guia/fichas que o feedback toca. Não reler o vault, a não ser que o feedback seja sobre canon (aí usar o agente `canon`, modo conferência).
2. Classificar cada item do feedback:
   - **local**: vale só pra este conto (fato da cena, frase específica).
   - **regra**: vale pra todo conto (tom, ritmo, registro, um traço de voz, algo a evitar).
   - **canon**: fato de lore novo ou corrigido. Vai em "Liberdades tomadas" ou em `propostas-vault.md`, nunca direto como canon.
   - **dúvida**: não dá pra saber se é local ou regra.
3. Aplicar os itens locais com edição pontual (trocar só os trechos afetados). Não reescrever o conto inteiro, a não ser que o Pedro peça. Não criar cópia `.vN.md` (D-009).
4. Subir `versao:` no frontmatter. Se o Pedro aprovou a leitura, `status: relido`.
5. Rodar `python3 scripts/lint.py --fix <conto>` e corrigir os `[ERRO]`.
6. Para cada **regra**: propor ao Pedro em uma linha onde ela entra (`guia/estilo.md`, `guia/narrativa.md` ou a ficha de voz) e a redação. Registrar só depois do ok, com "(decidido pelo Pedro, <data>, releitura de <conto>)".
   - Trecho aprovado ou rejeitado que ilustra a regra vira **exemplo** ou **anti-exemplo** em `guia/estilo.md`, curto, com a regra que ilustra.
7. Para cada **dúvida**: perguntar ao Pedro se é regra.
8. Commit pequeno por rodada de releitura, mensagem em PT-BR descrevendo o ajuste.

## Saída pro Pedro (linguagem humana, curta)
- O que mudou no conto (uma linha por ajuste).
- Regras propostas pro guia, esperando ok.
- Dúvidas.
