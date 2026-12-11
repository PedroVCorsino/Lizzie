# Decisões

> Documento gerado com IA (Claude).

## D-001 — Repositório próprio, vault como fonte de consulta

**Decisão:** a Lizzie vive em `PedroVCorsino/lizzie`. O vault `cosmogonia` continua sendo a wiki do canon, em formato de entrada, e funciona como cérebro da Lizzie.

**Por quê:** o vault e a prosa têm propósitos diferentes. Misturar os dois poluiria a wiki com texto narrativo e rascunho.

**Consequências:**
- O fluxo de leitura é vault → Lizzie.
- A Lizzie nunca escreve no vault. O que um conto inventa e for aprovado vira proposta em `propostas-vault.md`.
- **Pendente:** confirmar que o clone do vault só pra leitura, sem commit nem push, fica liberado como regra fixa deste projeto.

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
