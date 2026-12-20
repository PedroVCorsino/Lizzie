---
titulo: O quinto sócio
era: teste            # conto de teste, fora do canon da Cosmogonia
personagens: [Renata Aguiar, Tiago Moreno, Bia Sakamoto, Juliano Prates]
artefatos: []
locais: [apartamento do Tiago, Campinas]
fontes:
  vault: []
  guia:
    - guia/narrativa.md
  chats:
    - Pedido do Pedro (2026-12-20): conto sobre 4 amigos que fazem a própria engine de games e decidem se vale pagar uma licença Max do Claude
canon: nenhum
guia: narrativa v0 (com Continuidade, 2026-12-20)
versao: 1
status: rascunho
palavras: 1582
---

Toda engine caseira começa com a mesma frase, dita por alguém que acabou de perder uma tarde brigando com a engine dos outros: "a gente fazia uma melhor em um mês". Nenhuma ficou pronta em um mês. Algumas ficaram prontas.

A Tijolo tinha dois anos e quatro donos. Tiago Moreno escreveu o núcleo e a renderização; Renata Aguiar, o carregador de mapas, as ferramentas e a planilha onde moravam as contas; Bia Sakamoto, o som e quase toda a jogabilidade; Juliano Prates, os sprites, os shaders e a maior parte dos silêncios. O jogo que a Tijolo existia para rodar se chamava *Maré Baixa* e tinha uma faroleira, uma ilha e um sistema de colisão que não funcionava.

Num inverno sem frio, em Campinas, os quatro se reuniram para decidir se a Tijolo ganhava um quinto sócio que não comia pizza.

---

A reunião era às oito, na sala do Tiago, e às oito e quarenta Renata ainda estava esperando alguém fechar o jogo de luta.

— Última — disse Bia, sem tirar o olho da tela.

— Você disse última três últimas atrás.

— E foi verdade todas as vezes, na hora.

Renata abriu o notebook em cima da mesa de centro, entre uma caixa de pizza vazia e o tablet do Juliano, onde uma faroleira de dezesseis por dezesseis pixels subia uma escada em loop. Ela morava a dois quarteirões e tinha a chave reserva do Tiago desde a mudança dele, o que fazia dela, na prática, a síndica da Tijolo. A planilha já estava aberta. Ela tinha feito uma aba nova à tarde, chamada *IA*, e se arrependido do nome dez minutos depois, mas aí já tinha fórmula apontando pra ela.

Tiago desligou o videogame da tomada. Bia jogou o controle no sofá como quem entrega uma arma.

— Então — disse Tiago. Ficou em pé, o que ele só fazia quando tinha ensaiado. — A colisão.

— A gente sabe da colisão — disse Bia.

— A faroleira atravessou a parede do farol hoje de novo. Na quina. Só na quina, só quando ela pula de lado, só a trinta quadros. A sessenta não acontece.

— Então a gente trava em sessenta e lança.

— Bia.

— Tô ajudando.

Tiago respirou fundo.

— A inscrição da Mostra fecha em seis semanas. Faz três que eu tô nessa quina. Eu acho que a gente devia assinar o Max. O do Claude. O maior.

Renata já sabia que ia ser isso; ele tinha mandado dois links no grupo durante a semana e um áudio de quatro minutos que ela ouviu em velocidade dupla. Virou o notebook pra roda.

— Duzentos dólares por mês. Com o câmbio e o imposto do cartão, dá uns mil e duzentos reais. Dividido por quatro, trezentos.

— Trezentos é o meu plano de celular — disse Bia.

— O seu plano de celular é sessenta.

— Cinco planos de celular, então. Eu nem uso tanto o celular.

Juliano levantou os olhos do tablet pela primeira vez na noite, olhou a planilha, voltou pro tablet. A faroleira continuou subindo.

— Não é o dinheiro — disse Renata, e era um pouco o dinheiro, porque o aluguel dela vinha de freela e o freela de dezembro ainda não tinha pago. — É que a gente fez a Tijolo pra saber como cada coisa funciona. Foi o combinado. Se a gente não quisesse entender o motor, usava a Godot e estava com o jogo pronto faz um ano.

— Eu ia entender o código — disse Tiago.

— Você ia ler o código?

— Eu ia ler o código.

— Todo?

Ele abriu a boca e fechou.

— O carregador de mapas — disse Renata — eu escrevi na mão. Linha por linha. Demorou um mês e meio e eu sei onde está cada byte. Quando dá pau, eu sei onde olhar.

— Quando dá pau no seu carregador, quem olha sou eu, às duas da manhã — disse Tiago.

— Uma vez.

— Duas.

Bia levantou a mão, como na escola.

— Questão de ordem. Alguém aqui já usou o negócio pra alguma coisa séria? Ou a gente tá discutindo o cardápio de um restaurante que nunca entrou?

Silêncio. Tiago olhou pra Renata, Renata olhou pra Bia. Juliano pigarreou.

— O shader da água — disse ele.

Os três viraram.

— A minha irmã assina o Pro e não usa. Eu pedi a senha em outubro. — Ele deu de ombros, um ombro só. — Aquele reflexo que ondula. Eu não sabia fazer. Ele me explicou, eu fiz, deu errado, ele me explicou de novo. Na terceira eu entendi.

— Você escreveu ou ele escreveu? — perguntou Renata.

— Eu escrevi. Ele ficou olhando. — Juliano pensou. — Do jeito que dá pra um programa ficar olhando.

— Por que você não falou nada? — disse Tiago.

— Porque ia dar essa reunião.

Bia riu tão alto que o vizinho bateu no teto, ou no chão dele.

Renata olhou a coluna da planilha por um tempo. O reflexo da água era a coisa mais bonita do *Maré Baixa*. Ela tinha mostrado o gif pra mãe.

— Um mês — disse ela. — A gente assina um mês. No fim eu olho o quadro de tarefas e a gente decide se renova. E ninguém sobe código que não leu.

— Fechado — disse Tiago, rápido demais.

— Eu vou saber se você não leu.

— Fechado — disse ele de novo, mais devagar.

Bia pegou o controle do sofá.

— Agora é a última mesmo.

---

Três semanas depois de a Renata assinar o Max no cartão dela, numa terça, Juliano chegou ao apartamento do Tiago às onze da noite com dois cafés e encontrou a faroleira parada no meio de um corredor de pedra, pulando de lado contra a quina do farol, sem atravessar.

Na tela grande, ela batia e voltava. Batia e voltava. Alguém tinha deixado o teste rodando em loop e ninguém tinha coragem de desligar.

— Trinta quadros — disse Tiago do sofá, sem se virar. — Quinze. Dez. Eu testei a cinco. Não atravessa.

— Parabéns.

— Não fui eu. Quer dizer, fui eu. Ele achou o erro, eu entendi o erro, eu escrevi a correção. Era o arredondamento antes da soma. Três semanas num arredondamento.

Juliano entregou um café pra ele. O outro era da Renata, mas a Renata estava sentada no chão, de costas pro sofá, com o notebook no colo e uma cara que ele conhecia das madrugadas de entrega dela, então ele deixou o copo do lado dela sem falar nada.

— E o save? — perguntou Juliano.

Tiago fez uma careta.

O save tinha quebrado no sábado. Juliano soube pelo grupo, às três e pouco da manhã: uma mensagem da Bia que era só uma foto da tela com o inventário da faroleira cheio de lanternas, duzentas e cinquenta e cinco lanternas, e depois um áudio dela rindo até tossir. Tiago tinha pedido ao Claude o sistema de save inteiro numa sexta à noite, recebido em vinte minutos e subido às onze e meia, e às onze e meia ninguém está lendo nada direito.

— Ela tá consertando — disse Tiago, mais baixo.

— Eu tô ouvindo — disse Renata, sem levantar a cabeça.

Juliano sentou na poltrona e ficou olhando os dois. No notebook da Renata, uma janela tinha código e a outra tinha uma conversa comprida com o Claude. Ela digitava uma pergunta, lia a resposta, apagava metade do código, escrevia de novo com as próprias mãos. De vez em quando falava sozinha.

— Ele confunde o tamanho do campo. Escreve um byte, lê dois. Por isso o duzentos e cinquenta e cinco.

— Desculpa — disse Tiago.

— Você já pediu desculpa no sábado.

— Tô pedindo de novo, porque agora eu entendi o que eu fiz.

Renata parou de digitar. Juliano viu o pescoço dela relaxar meio centímetro, o que nela valia por um abraço.

Ela estendeu a mão pra trás sem olhar, e Tiago, depois de um segundo de confusão, entendeu e passou o café. Ela bebeu, fez cara de que estava frio, bebeu mais.

— Vem cá — disse ela. — Senta aqui que eu te mostro onde tá. Pra você saber da próxima vez.

Tiago desceu do sofá pro chão. Juliano abriu o tablet e começou a desenhar os dois de costas, em dezesseis por dezesseis, curvados sobre uma tela que não cabia em dezesseis pixels. A faroleira, na TV, continuava batendo na quina e voltando.

---

No último dia do mês, Renata abriu a planilha às sete da manhã, antes do café, porque se tomasse café antes ia ser generosa.

O quadro de tarefas estava aberto na outra janela. Colisão: feita. Save: refeito, por ela, com o Tiago sentado do lado. Iluminação do farol: feita pelo Juliano, que agora tinha a senha do Max e não precisava mais da irmã. Trilha da caverna: a Bia tinha usado o Claude só uma vez, pra perguntar se uma escala menor harmônica combinava com água, e depois tinha ignorado a resposta e feito do jeito dela. Menu de opções: por fazer. Faltavam treze dias pra inscrição.

Ela olhou a aba *IA*. A coluna de custo, a coluna de horas que ela tinha anotado toda noite num arquivo de texto e passado a limpo no domingo. Fez a conta duas vezes, porque sempre fazia duas vezes.

Na célula da linha *renovar?*, escreveu *sim*.

Depois pegou um bloco de post-it amarelo da gaveta, escreveu com caneta grossa *NINGUÉM SOBE O QUE NÃO LEU*, desceu a escada do prédio, atravessou dois quarteirões até o apartamento do Tiago, entrou com a chave reserva e colou na borda do monitor dele enquanto ele ainda dormia.

---

A *Maré Baixa* entrou na Mostra com quatro horas de folga. O post-it ficou no monitor por mais tempo que a assinatura da irmã do Juliano, e menos tempo que a Tijolo.

## Liberdades tomadas
- Todos os nomes, a engine Tijolo, o jogo *Maré Baixa*, a Mostra e Campinas — inventados para o teste — nenhuma nota (fora do canon).
- Preço do Max em duzentos dólares (plano maior) e conversão em torno de mil e duzentos reais — valor aproximado de referência, pode mudar — nenhuma nota.
- O Claude aparece como ferramenta que explica e erra (o save) — escolha de enredo para dar peso à regra da Renata — nenhuma nota.

## Em aberto contornado
- Nenhum (conto fora do canon).
