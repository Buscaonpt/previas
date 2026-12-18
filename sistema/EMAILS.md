# Textos dos e-mails (aprovados)

Campos entre [ ]: preencher para cada lead. [serviço] é o serviço principal em linguagem simples ("canalização", "remodelações", "ar condicionado"). [localidade] é a localidade do lead.

## Assuntos (rotação A → B → C → A)

- A: `[Nome]: mais pedidos de orçamento`
- B: `Fiz o novo site da [Nome]`
- C: `A [Nome] tem site?` (só na Versão A; na Versão B salta para o seguinte)

## Versão A (Sem site ou Só redes)

Bom dia,

Estive a pesquisar [serviço] em [localidade] e encontrei a [Nome] no Google, mas não consegui encontrar o vosso site.
(Só redes: "Estive a pesquisar [serviço] em [localidade] e encontrei a vossa página de Facebook, mas não consegui encontrar um site.")

Pode ser uma de duas coisas: ou ainda não têm site, ou têm, mas ele não está bem posicionado e quem procura os vossos serviços não chega lá. Em qualquer dos casos, há pedidos de orçamento a ir para a concorrência.

**Preparei uma prévia gratuita** de como o vosso site poderia ficar, com a vossa informação.

**Clique no link para ver a prévia:** [link completo, escrito por extenso e clicável]

[imagem telemóvel cid:att0] [botão "Ver a prévia no telemóvel" com o link] [imagem computador cid:att1]

**E o melhor: o site trabalha por vocês.** Cada pedido chega ao vosso e-mail com o nome, o telefone e o tipo de trabalho, para não perderem nenhum cliente.

O site que proponho inclui:
- **SEO local**, para aparecerem quando alguém pesquisa "[serviço] em [localidade]"
- **Design moderno**, pensado primeiro para o telemóvel
- **Formulário de orçamento ligado ao vosso e-mail**, para receberem os contactos de novos clientes a qualquer hora
- **Botão para ligar sempre visível**, para quem tem pressa

[caixa em destaque]
**Este site pode ser vosso por 280 € (IVA incluído)**
O que vê na prévia é exatamente o que recebe: design moderno, toda a vossa informação bem organizada, menu com acesso direto a cada secção, formulário ligado ao vosso e-mail, versão para telemóvel e SEO local.

Posso mostrar-lhe tudo numa chamada de 10 minutos, sem compromisso. Que dia lhe dá mais jeito?

Obrigada,
**Giuliana**
Buscaon | 932 499 959

P.S. Se não fizer sentido para vocês, é só responder e não insisto.

## Versão B (Site fraco)

Bom dia,

Estive a ver o site da [Nome] e reparei que [1 ou 2 problemas concretos encontrados na auditoria, ditos com cuidado, ex.: "no telemóvel os números não se podem tocar para ligar, e o site ainda tem o aspeto e o rodapé de 2015"]. Hoje a maioria das pessoas procura [serviço] pelo telemóvel, e um site assim faz perder chamadas e pedidos de orçamento.

**Preparei uma prévia gratuita** de como o vosso site poderia ficar, com o vosso logótipo, cores e informação.

**Clique no link para ver a prévia:** [link completo, escrito por extenso e clicável]

[imagem telemóvel cid:att0] [botão "Ver a prévia no telemóvel" com o link] [imagem computador cid:att1]

**E o melhor: o site trabalha por vocês.** Cada pedido chega ao vosso e-mail com o nome, o telefone e o tipo de trabalho, para não perderem nenhum cliente.

O novo site incluiria:
- **SEO bem feito**, para subir nas pesquisas de [serviços principais] em [localidade]
- **Design moderno**, que passa confiança logo no primeiro segundo
- **Formulário de orçamento ligado ao vosso e-mail**, para receberem os contactos de novos clientes a qualquer hora
- **Pensado para o telemóvel**, com [o contacto principal deles] a um toque de distância
- **Aproveitamos o vosso domínio atual**, sem perder o endereço que os clientes já conhecem

[caixa em destaque, igual à Versão A]
**Este site pode ser vosso por 280 € (IVA incluído)**
O que vê na prévia é exatamente o que recebe: design moderno, toda a vossa informação bem organizada, menu com acesso direto a cada secção, formulário ligado ao vosso e-mail, versão para telemóvel e SEO local.

Posso mostrar-lhe tudo numa chamada de 10 minutos, sem compromisso. Que dia lhe dá mais jeito?

Obrigada,
**Giuliana**
Buscaon | 932 499 959

P.S. Se não fizer sentido para vocês, é só responder e não insisto.

## Regras

- Nunca dizer que o formulário envia para WhatsApp.
- Nunca mencionar páginas extra, preços de páginas, "ótimas avaliações", perfil Google ou "rápido e seguro".
- Nunca prometer posições no Google.
- Envia sempre corpo em texto simples (`body`) e em HTML (`htmlBody`). No HTML: letra Arial 15px, largura máxima 600px, imagem do telemóvel a 260px com cantos arredondados, botão com a cor principal da prévia, caixa do preço com fundo claro, borda fina e título a 18px em negrito.
- **O link da prévia aparece sempre em 3 sítios:** no botão "Ver a prévia no telemóvel", na frase "Clique no link para ver a prévia: <link completo>" logo a seguir à apresentação da prévia e no texto simples (`body`, linha "Clique no link para ver a prévia: <link>").
- **As imagens não levam link** (no telemóvel, com link, deixam de se ver bem).
- **O botão é sempre uma tabela** (`<td bgcolor="#cor" style="background-color:#cor">` com o link dentro). Nunca pôr a cor de fundo só no `<a>`: o Gmail apaga-a e o botão fica branco sobre branco, invisível.
- O modelo HTML completo está em `sistema/modelos/email-visaq.html`. Copia-o e troca só o texto, o link e a cor do botão.
- Usa o rascunho da Visaq (assunto "Visaq: mais pedidos de orçamento") como exemplo de referência do HTML.
