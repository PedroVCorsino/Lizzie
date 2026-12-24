---
versao: 0
status: rascunho   # proposta da IA a partir do pedido do Pedro (2026-12-23); vale até ele ajustar
---
<!-- Gerado com IA (Claude). Formato para leitura por IA. -->

# Guia de wiki da Cosmogonia (v0)

Vale pra nota do vault: artefato, personagem, local, conceito, espécie, dinastia. Página de lore publicada no Claude segue "Ordem", "Texto" e "Informação nova", com as diferenças que estão na skill `wiki`. Poder e habilidade seguem `Poderes/README.md` do vault; daqui só valem "Texto" e "Informação nova". Prosa de conto segue `guia/narrativa.md`, não este arquivo.

## Pedido do Pedro (2026-12-23)
- Texto organizado de maneira coerente, mais humano, interessante de ler.
- Informação nova reorganiza a nota numa ordem que faça sentido. Nunca empilhar no começo nem no fim.

## Leitor
- Alguém que gosta do universo e abriu esta nota primeiro. Entende a coisa pelo Resumo; quem quer desenhar ou escrever a cena acha o número sem procurar.
- A nota descreve como a coisa **é hoje**, como se tivesse sido escrita de uma vez. Não narra como a nota mudou.

## Ordem
Princípio: cada seção responde à pergunta que a anterior deixou. Do que é e por que importa, pro como funciona, pro detalhe técnico, pro que falta decidir.

- **Artefato:** Resumo (o que é, de quem, por que existe, o que a torna única) → origem → o que ela significa pro dono, se houver → como é (o que não muda) → como mudou (fases em ordem cronológica de dentro da história) → como se usa → regras e limites → conexões → bastidores (inspirações, arte, plausibilidade, etimologia) → em aberto → histórico.
- **Personagem:** quem é e o que quer → de onde veio → como é (temperamento, corpo, fala) → relações que o movem → trajetória → habilidades e armas → bastidores → em aberto → histórico. `Genealogia` e `Relações` do template ficam onde o template põe: são lidas pelos diagramas.
- **Local:** o que é e como é estar lá → geografia → povo e costumes → história → o que acontece lá na trama → conexões → bastidores → em aberto → histórico.
- **Conceito, espécie, dinastia:** a ideia em uma frase → como funciona → exceções e limites → onde aparece → bastidores → em aberto → histórico.

É ordem padrão, não formulário. Pular seção sem conteúdo, juntar seções magras, renomear pro assunto ("A forja dos gêmeos" diz mais que "Origem"). Se a graça do objeto está no mecanismo, o mecanismo sobe.
- `## Resumo` é obrigatório e vem primeiro (template do vault). Exceção: personagem, onde vem depois de Genealogia e Relações.
- Era no primeiro ou segundo parágrafo.

## Texto
- Prosa pra causa, história, motivo e significado. Tabela pra medida e comparação entre fases. Lista só pra itens de fato paralelos. Seção de lore não é lista de frases soltas: se um bullet explica o outro, vira parágrafo.
- Abrir o parágrafo pelo que interessa e ligar cada fato à consequência: "o ricasso é longo porque ele descansa a espada no ombro", em vez de medida numa linha e uso em outra.
- O concreto e estranho da nota sobe: o detalhe que só existe aqui abre a seção. O genérico desce ou some na frase.
- Tabela com célula de mais de duas frases: a explicação sai pra prosa, a célula fica com o dado.
- Tom de quem conhece a história e conta direito. Sóbrio, com vida. Presente pra como a coisa é; passado pro que aconteceu.
- Sem adjetivo de propaganda ("lendária", "imponente", "icônica"), sem frase de efeito fechando parágrafo, sem "não é só X, é Y", sem trio de adjetivos, sem pergunta retórica, sem seção que repete o Resumo.
- Tema (escolha vs. destino etc.) só quando a nota já o liga à coisa. Dizer uma vez, sem moral.
- Negrito pro termo que alguém vai procurar, não pra ênfase. Um fato mora num lugar só; o resto aponta com link.
- Manter palavras do Pedro que têm graça (apelido, comparação, frase curta). Não polir até ficar neutro.
- Texto interessante vem de arranjo e de causa, nunca de fato inventado. Cena, sensação ou motivo que não está na fonte não entra.

## Informação nova
1. Achar a pergunta que ela responde e ir pra seção que responde isso.
2. Reescrever o parágrafo em volta como se sempre tivesse estado ali. Se muda o que a coisa é, reescrever também o Resumo.
3. Procurar na nota inteira tudo que ela contradiz ou torna repetido (tabela, resumo, legenda, "Em aberto") e acertar junto.
4. Se ela não cabe em seção nenhuma, a estrutura está errada: refazer a ordem, não criar "Atualização" nem callout.
5. Data não entra no título nem no corpo. Vai no Histórico. Única exceção: a marca de contradição.

## Callouts
- `[!question] Em aberto`: um só, com todas as perguntas. Resolvida sai da lista e vira texto.
- `[!warning]`: só contradição de canon por resolver, junto do trecho afetado, ou segredo/spoiler.
- Marca de contradição (D-012), sempre neste formato, porque `scripts/contradicoes.py` procura por ele:
  ```
  > [!warning] Contradição (<data em que foi achada>): <assunto>
  > - <versão A> (<de onde vem>)
  > - <versão B> (<de onde vem>)
  > - **No texto por enquanto:** <versão usada e por quê, ou nenhuma>
  ```
  Uma marca por contradição, só na nota dona do assunto; a outra nota não repete. Não duplicar em "Em aberto": lá fica o que ninguém decidiu, aqui o que foi dito de dois jeitos. Resolvida: tirar a marca, acertar todas as notas envolvidas e pôr uma linha no Histórico.
- `[!note]- Histórico`: último bloco da nota, recolhido. Uma linha por data: o que mudou e o que valia antes. É o único lugar de "decidido em", "antes era", "redesenho".
- Callout de "redesenho" ou "decidido" no topo: dissolver no texto.
- Aviso que muda quem pode ler ou usar a nota (segredo, spoiler, rascunho) continua no topo.

## Checagens
- Lendo só o Resumo: dá pra saber o que é, de quem e por que interessa?
- Lendo só os títulos: contam uma progressão?
- Dá pra perceber qual informação chegou por último? Se dá, ainda está empilhado.
- Algum parágrafo serviria pra qualquer outra espada, cidade ou pessoa? Cortar ou trocar pelo específico.
