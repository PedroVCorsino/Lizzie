<!-- Gerado com IA (Claude). Formato para leitura por IA. -->
# Modelo de perfil de estilo

## Uso
- Um arquivo por obra/autor: `perfis/<id>.md`.
- Frontmatter = eixos com valores do vocabulário abaixo (lint e composição leem daqui).
- Corpo = regras imperativas pra quem escreve + checagens pra quem revisa + demonstração.
- Proibido guardar trecho da obra. Demonstração sempre original. Cena de teste fixa: garoto percebe que o professor substituto não tem sombra.

## Vocabulário dos eixos
- `pessoa`: `1` | `2` | `3`
- `tempo`: `passado` | `presente`
- `narrador`: `protagonista` | `personagem-secundario` | `neutro` (sem identidade) | `persona` (identidade própria, fora da trama)
- `distancia`: `colada` (só o que o focal percebe) | `proxima` (focal + indireto livre) | `variavel` | `afastada`
- `momento`: `simultaneo` | `retrospectivo-proximo` | `retrospectivo-distante` | `cronista` (sabe tudo, conta depois) | `indefinido`
- `interlocutor`: `leitor` | `personagem` | `nenhum`
- `rotacao_pov`: `nenhuma` | `por-capitulo` | `por-cena` | `livre` (narrador sai do focal quando quer)
- `tom`: lista livre de rótulos curtos
- `antecipacao`: `nenhuma` | `leve` | `explicita`
- `metricas`: `medidas` | `nao-medidas`

## Esqueleto
```
---
id:
obra:
autor:
ano:
fontes: []
metricas: nao-medidas
eixos:
  pessoa:
  tempo:
  narrador:
  distancia:
  momento:
  interlocutor:
  rotacao_pov:
  tom: []
  antecipacao:
---
## Essência
## Regras
## Evitar
## Modulação
## Checagens do revisor
## Ganchos Cosmogonia
## Métricas
## Demonstração
```
