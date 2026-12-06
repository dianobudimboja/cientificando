# referencia-visual — protótipo de referência (HTML/CSS estático)

Abrir `index.html`, `projecto.html` e `organizacao.html` directamente no navegador. As capturas `captura-*-{desktop,mobile}.png` mostram o resultado a 1440 px e a 390 px.

**Normativo (o Claude Code deve igualar):**
- tokens, tipografia, espaçamentos, grelha, cores e estados (`site.css`);
- a estrutura e a ordem das secções;
- os componentes (anel do método, rastreador de fases, ficha de projecto, lista de soluções);
- a iconografia (Lucide, contorno, 16/20/24);
- os textos das secções, também em `08-paginas.md`.

**Ilustrativo (NÃO copiar como dados):**
- as **fases** dos projectos no pipeline e na ficha da Nexa: são exemplos de desenho; as reais vêm da BD depois de confirmadas;
- as fotos da equipa: só são publicadas com autorização; sem ela, o componente mostra o monograma;
- links `href="#"`: as rotas reais estão em `02` §4.

O protótipo é HTML estático, gerado por script. **Não é código de produção**: os componentes React são escritos de raiz (`06`), usando este CSS como fonte dos valores.
