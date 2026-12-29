# Boa Vida Repasses — site

Site em boavidarepasses.com.br (GitHub Pages). Marca separada da House Car: nada de "House Car" no site, nos laudos ou nos textos.

## Como adicionar um carro
1. Criar `estoque/<slug>/` com `site1.jpg..siteN.jpg`, `laudo-cautelar.pdf` (placa, chassi, motor, QR e o **solicitante** borrados) e `laudo-capa.jpg` (1ª página, 480 px).
2. Incluir o carro em `ferramentas/carros.json` (nome, versao, ano, km, cambio, combustivel, cor, portas, fotos, selos, laudo {empresa, data, resultado}, status). Sem lista de opcionais: a página é para revendedores e fica enxuta (decisão do Fernando, 23/12/2026).
3. Rodar `python3 ferramentas/gerar.py` e publicar.

Fotos: sem nenhum selo da loja (ex.: "PREÇO REAL"). Se a foto vier com selo, tirar antes de publicar. A placa fica coberta pela moldura da financeira.

Vídeos (opcional, `"videos": true`): `externo.mp4` e `interno.mp4` com legenda embutida, mais as capas `externo-capa.jpg` e `interno-capa.jpg` (720x1280, fundo azul da marca, "VEJA POR FORA"/"VEJA POR DENTRO"). Sem selo da loja nas capas.

Página do carro: sem preço (o valor vai no grupo/WhatsApp), `noindex`, botão "Negociar no WhatsApp" com o carro na mensagem.

## Carro vendido
Trocar `status` para `"vendido"` (e, se souber, `"vendido_em": "dd/mm/aaaa"`) e gerar de novo: o carro sai do estoque, a página avisa que foi vendido sem mostrar o km, o laudo cautelar nem os vídeos (o gerador apaga os arquivos do laudo e dos vídeos da pasta do carro), e ele entra em "Últimos repasses" na página inicial (os 6 mais recentes). Conferência diária pelo site da loja (houseiguacucar.com.br/Veiculos): carro do repasse que sumiu de lá é marcado como vendido.

- `foto_km`: número da foto que mostra o painel com o km. Quando o carro vira repassado, o gerador apaga essa foto e renumera as outras (carro repassado nunca mostra km nem cautelar).
- `vendido_em` só ordena "Últimos repasses"; a data nunca aparece no site.
- `estoque/lancha-cimitarra-270/` é página feita à mão (cota de lancha, com preço). No carros.json fica com `"manual": true`: o gerador não refaz a página, só põe o card na página inicial (campos linha, mini, btn, wabtn).
- Página inicial: status (campo `negociacao: true` mostra "Em negociação"), "Chegou hoje/esta semana" pelo campo `entrada` (AAAA-MM-DD) e "X% abaixo da FIPE" pelo campo `abaixo_fipe` (calculado à mão com o preço da planilha; o preço nunca vai para o site). O total de repassados ("82 carros…") está escrito no index.html.
- `lojistas/` é a página "Para lojistas novos" (feita à mão): regras, como funciona e botão do grupo. O número de repassados (83) está nela e no index.html.
