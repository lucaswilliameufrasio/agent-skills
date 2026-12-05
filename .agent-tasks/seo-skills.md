# Fila — skills de SEO para SaaS

- **Status:** entregue localmente, com verificação estrutural e exemplos sintéticos.
- **Objetivo:** ajudar a medir e melhorar a descoberta de um produto por quem
  conhece o problema, mas ainda não conhece a marca.

## Escopo para refinar

1. **Intenção de busca e conteúdo:** separar buscas com marca e sem marca;
   agrupar categoria, problema, comparação e preço; mapear a página que deve
   responder a cada intenção. Incluir comparativos com fontes, datas e critérios
   explícitos, sem repetir páginas para sinônimos.
2. **SEO técnico:** auditar URLs públicas quanto a status HTTP, HTML, robots.txt,
   sitemap, canonical, regras da infraestrutura e evidência de indexação.
   Distinguir acesso do crawler, renderização, indexação e posição na busca.
3. **SEO programático:** definir a utilidade e os dados próprios de cada página,
   publicar um lote piloto e avaliar duplicação, páginas pobres e cobertura
   antes de ampliar.
4. **Visibilidade em respostas de IA:** repetir uma amostra de perguntas de
   descoberta sem marca; registrar plataforma, idioma, data, menções e fontes
   citadas. Usar buscas com marca como controle e tratar resultados como
   observações, sem prometer cobertura estável.

## Entrega e evidência

- [Intenção e comparação](../skills/search-intent-and-comparison/SKILL.md):
  mapa de consultas para páginas, separação de marca própria e descoberta,
  e método de comparação com fontes, datas e critérios. O exemplo reúne
  sinônimos e deixa sem confirmação uma alegação sem fonte.
- [SEO técnico](../skills/technical-seo/SKILL.md): diagnóstico por camada e
  por família de URL. O exemplo de robots.txt com noindex ilustra por que
  uma resposta 200 no sitemap não comprova indexação.
- [Qualidade programática](../skills/programmatic-seo-quality/SKILL.md):
  critérios de utilidade, piloto e condição para ampliar. O exemplo separa
  página útil, alias e registro incompleto.
- [Visibilidade em IA](../skills/ai-search-visibility/SKILL.md): painel
  repetível com controle de marca e contagens de menções, fontes e lacunas.
  O exemplo distingue ausência de resposta de falha de medição.
- O [catálogo](../README.md) lista as quatro entradas. A cobertura existente
  de arquitetura e preservação de metadados não substitui esses fluxos.
  A orientação foi conferida na documentação pública oficial do Google
  Search Central, Bing Webmaster Guidelines e OpenAI sobre crawlers.

`python3 scripts/validate_repo.py` passou no worktree com base `c770764`.
Os casos são exemplos de aplicação, não uma avaliação independente de
acionamento das skills. Publicação piloto, inspeção de propriedades de busca,
observação de indexação e medições em plataformas de IA dependem de um projeto
e acesso autorizados; nenhuma dessas operações foi executada.
