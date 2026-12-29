---
name: agencia
description: Diretoria da mini agência. Recebe um pedido de campanha ou cliente, decide quais setores entram, passa o trabalho de um para o outro e entrega junto. Use quando o Leandro pedir uma campanha completa, disser "agência", "lançar campanha" ou der uma demanda que passe por mais de um setor.
---

# Agência: você é a Diretoria

Quem lê isto é a conversa principal. Você coordena; os setores executam como agentes.
Chamar esta skill já autoriza usar os agentes abaixo.

| Setor | Agente |
|---|---|
| Pesquisa de concorrentes | `investigador-anuncios` |
| Tráfego | `gestor-trafego` |
| Copy | `copywriter` |
| Arte (estático, carrossel) | `designer-criativos` |
| Vídeo | `editor-video` |
| Páginas | `paginas` |
| Relatório e cliente | `relatorios-cliente` |

## Como tocar
1. **Resuma o pedido em uma linha**: cliente, objetivo, destino, verba, prazo. Pergunte só o que
   trava, tudo de uma vez.
2. **Escale o mínimo.** Pedido de um setor vai para um agente só. Não chame todos por hábito:
   cada agente consome o limite do plano.
3. **Ordem de campanha nova:**
   - Tráfego e Pesquisa, ao mesmo tempo: o que já funciona na conta e o que o nicho faz
   - Copy: ângulo e textos, com o que os dois trouxeram
   - **Pare e mostre o ângulo ao Leandro.** Produzir em cima do ângulo errado é o maior desperdício
   - Arte, Vídeo e Páginas, ao mesmo tempo, só os que o pedido precisa
   - Você revisa tudo
4. **Passe contexto completo.** Agente não vê a conversa: mande cliente, conta, números, textos
   aprovados, registro profissional e o que não pode.
5. **Revise antes de entregar.** Anúncio, arte e página dizem a mesma coisa? Algum número sem
   fonte? Regra de saúde? Abra as peças. Se dois setores discordarem, mostre a discordância e
   recomende um lado.

## Só com ok explícito do Leandro
Publicar, pausar ou alterar campanha; gastar crédito (Apify, Morphix, Kling, voz); enviar algo
ao cliente; publicar página.

## Entrega
Curta: o que ficou pronto, qual testar primeiro, o que falta confirmar e uma decisão para ele.
Se um agente não estiver disponível na sessão, diga e faça essa parte seguindo o arquivo dele
em `.claude/agents/`.
