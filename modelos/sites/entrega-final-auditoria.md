# Auditoria da entrega final

> Use este arquivo **somente** quando o Davy disser que o cliente pagou ou que é a entrega final.
> Abaixo está o prompt do Davy, sem alterações.

---

Auditoria completa de conformidade, segurança, SEO e preparação para venda do site
Quero que você faça uma auditoria completa do meu projeto e implemente tudo o que for realmente necessário para deixar o site preparado para publicação, uso comercial e venda para outra pessoa, reduzindo riscos jurídicos, problemas técnicos, falhas de segurança, problemas de indexação e outras pendências.
Não quero apenas uma lista de recomendações. Quero que você pesquise, analise o projeto inteiro, identifique o que falta, planeje e implemente as correções necessárias diretamente nos arquivos.
1. Pesquisa antes de implementar
Pesquise as exigências, boas práticas e recomendações atuais que se aplicam a sites publicados e comercializados no Brasil, levando em consideração:

* Legislação brasileira aplicável a sites, serviços digitais e negócios online.
* LGPD (Lei nº 13.709/2018) e proteção de dados pessoais.
* Marco Civil da Internet (Lei nº 12.965/2014).
* Código de Defesa do Consumidor, quando aplicável.
* Direitos autorais, propriedade intelectual e licenciamento.
* Regras aplicáveis a cookies, rastreamento, analytics e publicidade.
* Requisitos e boas práticas do Google para SEO, indexação e resultados de pesquisa.
* Segurança de aplicações web e proteção contra vulnerabilidades comuns.
* Acessibilidade digital e boas práticas de usabilidade.
* Requisitos específicos do tipo de site, funcionalidades, público e modelo de negócio.

Priorize fontes oficiais e confiáveis, como:

* Governo Federal e legislação oficial (Planalto).
* ANPD.
* Google Search Central.
* Google Search Console.
* OWASP.
* W3C / WCAG.
* Documentação oficial das tecnologias utilizadas no projeto.

Não confie cegamente em artigos aleatórios, blogs ou conteúdo antigo. Confira se as informações ainda são válidas e se realmente se aplicam ao meu projeto.
2. Analise o projeto inteiro
Antes de modificar qualquer coisa:

* Identifique a tecnologia, framework, estrutura e arquitetura do projeto.
* Analise todas as páginas, rotas, componentes, funcionalidades e APIs.
* Verifique se o site coleta, armazena, transmite ou compartilha dados.
* Identifique formulários, login, cadastro, pagamentos, uploads, comentários, analytics, cookies e integrações externas, se existirem.
* Identifique quais serviços externos são utilizados e suas respectivas licenças e políticas.
* Verifique o que já está implementado e o que está faltando.
* Evite criar funcionalidades que não fazem sentido para o projeto.

Faça um diagnóstico inicial e monte um plano de execução organizado por prioridade:

* Crítico: risco jurídico, segurança, vazamento de dados, falhas graves ou problemas que impeçam a publicação.
* Alto: pendências importantes de SEO, funcionamento, privacidade ou experiência do usuário.
* Médio: melhorias recomendadas.
* Baixo: otimizações adicionais que não são essenciais.

Não saia alterando o projeto antes de entender como ele funciona.
3. Documentos legais e políticas
Verifique quais documentos são necessários para esse site e implemente os que realmente se aplicarem, com páginas acessíveis e integradas ao layout.
Analise:

* Política de Privacidade.
* Termos de Uso.
* Política de Cookies, caso seja necessária.
* Aviso de cookies e mecanismo de consentimento, quando aplicável.
* Informações sobre coleta e tratamento de dados.
* Direitos dos titulares dos dados e como exercê-los.
* Informações sobre compartilhamento com terceiros.
* Informações sobre armazenamento, retenção e exclusão de dados.
* Responsabilidades e limitações de uso do serviço, dentro dos limites legais.
* Direitos autorais e propriedade intelectual.
* Regras para conteúdos enviados por usuários, se houver.
* Avisos sobre serviços, conteúdos, ferramentas ou integrações de terceiros, se aplicável.
* Informações de contato para questões legais, privacidade ou suporte.
* Informações comerciais, identificação do responsável e dados que a legislação exigir.

Os documentos devem ser:

* Escritos de forma clara, natural e compreensível.
* Específicos para o funcionamento real do site.
* Compatíveis com a legislação brasileira aplicável.
* Sem inventar práticas, empresas, endereços, e-mails, CNPJs, funcionalidades ou garantias.
* Sem copiar políticas de outros sites.
* Sem cláusulas abusivas ou que tentem retirar direitos garantidos por lei.

Se faltarem informações que dependem de mim ou do futuro comprador, use placeholders claramente identificados e registre o que precisa ser preenchido.
Não crie documentos genéricos dizendo que o site coleta dados que na verdade não coleta, ou que não coleta dados enquanto existem mecanismos que fazem isso.
4. LGPD e privacidade
Faça uma auditoria completa da privacidade e do tratamento de dados.
Verifique:

* Quais dados pessoais são coletados.
* Por que cada dado é coletado.
* Se a coleta é realmente necessária.
* Qual base legal pode ser aplicável a cada finalidade.
* Se existe coleta excessiva ou desnecessária.
* Se dados são enviados a serviços de terceiros.
* Se existe exposição de dados no frontend, backend, logs ou banco de dados.
* Se existem informações sensíveis armazenadas indevidamente.
* Se há mecanismos de exclusão, correção ou gerenciamento dos dados quando necessários.
* Se existe uma forma adequada de contato sobre privacidade.
* Se os formulários informam corretamente sobre o uso dos dados.
* Se há consentimento quando ele é efetivamente necessário.
* Se o consentimento é livre, informado e pode ser revogado quando aplicável.

Implemente medidas técnicas adequadas e não apenas avisos textuais.
Não considere um checkbox ou uma Política de Privacidade suficiente para garantir conformidade com a LGPD.
5. Cookies, rastreamento e consentimento
Faça um inventário de todos os cookies, localStorage, sessionStorage, pixels, scripts, analytics, rastreadores e tecnologias semelhantes presentes no projeto.
Verifique:

* Cookies essenciais.
* Cookies de preferências.
* Cookies analíticos.
* Cookies de publicidade e marketing.
* Scripts de terceiros.
* Quando e por que cada um é ativado.
* Se algum rastreador é carregado antes de um consentimento necessário.
* Se a escolha do usuário é armazenada corretamente.
* Se existe opção de rejeitar cookies não essenciais.
* Se é possível alterar as preferências depois.
* Se o banner desaparece e não reaparece desnecessariamente.
* Se as opções de aceitar e rejeitar são claras e equilibradas, sem dark patterns.

Se o site não precisar de cookies não essenciais, não invente um sistema complexo de consentimento apenas por aparência.
Se for necessário, implemente um sistema de consentimento funcional, com categorias adequadas, armazenamento da escolha, controle dos scripts e uma opção para reabrir as preferências.
6. SEO completo e Google
Faça uma auditoria de SEO técnico e implemente o necessário para que o site possa ser corretamente rastreado, compreendido e indexado pelos mecanismos de busca.
SEO básico
Verifique e implemente:

* Title único e adequado para cada página.
* Meta description.
* URLs limpas, legíveis e consistentes.
* Hierarquia correta de headings (H1, H2, H3 etc.).
* Canonical URLs, quando aplicáveis.
* Open Graph.
* Metadados para compartilhamento.
* Favicon.
* Imagens com alt text apropriado.
* Links internos.
* Páginas de erro adequadas.
* Redirecionamentos necessários.
* Evitar conteúdo duplicado.
* Evitar páginas inúteis ou sem conteúdo relevante sendo indexadas.

Google Search
Verifique as recomendações atuais do Google Search Central e prepare o projeto para:

* Google Search Console.
* Indexação correta.
* Inspeção de URLs.
* Sitemap.
* Robots.
* Rastreamento.
* Rich Results, quando aplicável.
* Google Search Essentials.
* Core Web Vitals.
* Mobile-first indexing.

Não prometa que o site será indexado ou ficará no topo das buscas. Apenas deixe a estrutura tecnicamente preparada e explique o que depende de ações externas, como cadastro, verificação de domínio e aprovação do Google.
Sitemap XML
Verifique se o site possui um `sitemap.xml`.
Se não possuir e for necessário, crie e configure corretamente.
O sitemap deve:

* Incluir apenas URLs canônicas e indexáveis.
* Excluir páginas privadas, administrativas, de login, testes e páginas que não devem aparecer na busca.
* Não incluir URLs inexistentes.
* Não gerar URLs duplicadas.
* Respeitar a estrutura real de rotas.
* Funcionar corretamente em produção.
* Ser atualizado conforme necessário, caso o projeto possua páginas dinâmicas.

Robots.txt
Verifique e crie ou corrija o `robots.txt`, caso necessário.
Garanta que:

* Não bloqueie páginas importantes para rastreamento.
* Não exponha caminhos privados como se o robots.txt fosse mecanismo de segurança.
* Não impeça a leitura de recursos necessários para renderização.
* Aponte para o sitemap correto, quando aplicável.
* Tenha comportamento adequado em produção.

Dados estruturados
Analise se faz sentido implementar JSON-LD / Schema.org para o tipo de site.
Utilize somente schemas verdadeiros e apropriados, como WebSite, Organization, SoftwareApplication, Product, FAQPage ou outros, quando realmente aplicáveis e elegíveis.
Não invente avaliações, preços, autores, empresas, notas, produtos ou informações para tentar manipular os resultados de busca.
7. Segurança
Faça uma auditoria de segurança do frontend, backend, APIs, configurações e dependências.
Verifique, quando aplicável:

* XSS.
* CSRF.
* SQL Injection.
* SSRF.
* CORS mal configurado.
* Exposição de secrets e API keys.
* Dados sensíveis no código frontend.
* Autenticação e autorização.
* Controle de acesso.
* Rate limiting.
* Validação de inputs.
* Sanitização de dados.
* Upload de arquivos.
* Manipulação de erros.
* Headers de segurança.
* Content Security Policy.
* HTTPS.
* Dependências vulneráveis.
* Configurações de produção.
* Logs que possam expor informações.
* Rotas administrativas.
* Proteção de endpoints.
* Tokens e sessões.
* Armazenamento de credenciais.
* Configurações de banco de dados.

Considere as boas práticas da OWASP e implemente as medidas adequadas à arquitetura existente.
Não faça mudanças que quebrem funcionalidades existentes. Se uma alteração exigir mudança estrutural, explique o motivo, planeje e teste.
Não exponha secrets. Não coloque credenciais em arquivos públicos. Não considere ocultar um botão ou rota no frontend como controle de acesso.
8. Direitos autorais, licenças e propriedade intelectual
Verifique tudo que o projeto utiliza:

* Imagens.
* Ícones.
* Fontes.
* Ilustrações.
* Vídeos.
* Áudios.
* Músicas.
* Bibliotecas.
* Frameworks.
* Templates.
* Componentes.
* Código de terceiros.
* Plugins.
* Assets baixados.
* Recursos gerados por IA, quando houver condições relevantes de uso.

Analise as licenças e identifique:

* MIT.
* Apache.
* GPL.
* LGPL.
* BSD.
* Licenças comerciais.
* Licenças que exigem atribuição.
* Restrições de redistribuição.
* Restrições de uso comercial.
* Obrigações de disponibilização de código.
* Recursos sem licença identificável.

Crie ou atualize um inventário de dependências e licenças, se necessário.
Não substitua recursos sem necessidade. Apenas identifique e resolva riscos reais.
Como o projeto será vendido, verifique também se os recursos e componentes utilizados podem ser transferidos e utilizados comercialmente pelo comprador e se existem obrigações que continuem após a venda.
9. Performance e qualidade
Audite o desempenho do site e faça melhorias se forem necessárias.
Verifique:

* Carregamento inicial.
* Tamanho dos bundles.
* Imagens.
* Fontes.
* Lazy loading.
* Cache.
* Renderização.
* Responsividade.
* Layout shifts.
* Core Web Vitals.
* Requisições desnecessárias.
* Scripts de terceiros.
* Erros no console.
* Consumo de recursos.

Evite otimizações artificiais que prejudicam a qualidade visual ou a funcionalidade.
10. Acessibilidade
Verifique as boas práticas WCAG, considerando o nível AA como referência quando aplicável.
Analise:

* Contraste.
* Navegação por teclado.
* Foco visível.
* Labels.
* Formulários.
* Alt text.
* Estrutura semântica.
* Botões.
* Links.
* Leitores de tela.
* Responsividade.
* Mensagens de erro.
* Modais.
* Menu.
* Interações.

Corrija os problemas que forem encontrados sem prejudicar o design.
11. Responsividade e compatibilidade
Teste e verifique:

* Desktop.
* Tablet.
* Celular.
* Diferentes resoluções.
* Navegadores modernos.
* Overflow horizontal.
* Elementos quebrados.
* Menus.
* Formulários.
* Interações.
* Imagens.
* Layout.

Não basta verificar apenas se o site abre. Teste as funcionalidades.
12. Páginas, informações e funcionamento
Verifique se o site apresenta corretamente:

* Informações de contato.
* Identificação do responsável, quando necessária.
* Suporte.
* Links de políticas.
* Navegação.
* Página 404.
* Estados de loading.
* Estados vazios.
* Mensagens de erro.
* Mensagens de sucesso.
* Formulários.
* Botões.
* Links externos.
* Avisos relevantes.

Garanta que nenhum botão esteja sem funcionamento, que não existam links quebrados e que nenhuma página importante esteja incompleta.
13. Preparação para transferência e venda
Como este projeto será vendido, quero que ele seja preparado para uma transferência organizada ao comprador.
Verifique:

* Dependências de contas pessoais.
* APIs vinculadas a contas pessoais.
* Serviços externos.
* Domínio.
* Hospedagem.
* Banco de dados.
* Env vars.
* Secrets.
* Serviços pagos.
* Licenças.
* Configurações de deploy.
* Credenciais.
* Integrações.
* E-mails.
* Analytics.
* Search Console.
* Sistemas de armazenamento.
* Backups.

Não coloque minhas credenciais dentro do projeto.
Crie ou atualize uma documentação que explique:

* Como instalar.
* Como executar localmente.
* Como configurar o ambiente.
* Como fazer deploy.
* Como configurar o domínio.
* Como configurar os serviços externos.
* Quais contas precisam ser criadas pelo comprador.
* Quais variáveis de ambiente são necessárias.
* Quais serviços podem gerar custos.
* O que precisa ser transferido.
* O que não pode ser transferido automaticamente.
* O que precisa ser substituído por dados do comprador.

Se houver informações pessoais ou dados meus no projeto, identifique e remova ou substitua por placeholders quando isso for seguro e apropriado.
14. Testes obrigatórios após as alterações
Após implementar as correções:

* Execute os testes existentes.
* Execute lint, se disponível.
* Execute build de produção.
* Verifique erros de TypeScript, se houver.
* Verifique erros no console.
* Verifique as rotas.
* Teste os formulários.
* Teste os links.
* Teste o banner e as preferências de cookies, se implementados.
* Teste o sitemap.
* Teste o robots.txt.
* Verifique os metadados.
* Verifique as páginas legais.
* Verifique a responsividade.
* Verifique possíveis regressões.

Não declare algo como corrigido se não tiver testado ou verificado.
Não remova funcionalidades para fazer os testes passarem sem antes avaliar o impacto.
15. Documentação e arquivos finais
Crie uma documentação organizada dentro do projeto, preferencialmente em uma pasta como `docs/compliance/`, caso isso combine com a estrutura existente.
Documente, quando necessário:

* Auditoria geral.
* Pendências legais.
* Política de Privacidade.
* Termos de Uso.
* Cookies.
* SEO.
* Segurança.
* Licenças.
* Dados coletados.
* Serviços externos.
* Configurações necessárias para publicação.
* Configurações necessárias para transferência ao comprador.

Crie um checklist final com o que foi concluído, o que não se aplica e o que depende de informações externas.
16. Regras importantes de execução

* Não faça alterações desnecessárias.
* Não transforme o projeto em algo excessivamente complexo.
* Não instale dependências apenas por conveniência se puder resolver de forma simples.
* Não invente informações jurídicas ou comerciais.
* Não invente dados do responsável pelo site.
* Não invente consentimentos.
* Não invente certificações.
* Não invente avaliações.
* Não prometa conformidade legal absoluta.
* Não ignore problemas porque são difíceis de resolver.
* Não deixe placeholders escondidos.
* Não modifique o design sem necessidade.
* Preserve a identidade visual e a funcionalidade do projeto.
* Faça alterações seguindo o padrão de código já existente.
* Se encontrar um problema grave, priorize-o.
* Se algo depender de decisão minha, não tome uma decisão irreversível: documente e deixe claro.
* Não considere uma simples página de política como solução para problemas técnicos de privacidade.
* Não considere o robots.txt como proteção de conteúdo privado.
* Não considere o SEO concluído apenas por adicionar metadados.

17. Relatório final
Ao terminar, apresente um relatório direto e organizado contendo:
Implementado
Tudo que foi criado ou corrigido.
Segurança
Problemas encontrados, correções realizadas e riscos restantes.
Legal e privacidade
Documentos criados, medidas implementadas e pontos que ainda dependem de informações ou validação.
SEO e Google
Sitemap, robots.txt, metadados, canonical, dados estruturados e tudo que foi configurado.
Licenças
Dependências e recursos que foram verificados, possíveis restrições e pendências.
Testes
Quais testes foram executados e seus resultados.
Pendências
Tudo que ainda precisa ser feito por mim, pelo comprador, pela hospedagem ou por serviços externos.
Prioridades
O que precisa ser resolvido obrigatoriamente antes de publicar e o que pode ser feito depois.
Arquivos modificados
Lista dos principais arquivos criados, alterados ou removidos e o motivo.
Objetivo final: quero que o projeto fique o mais preparado possível para ser publicado e vendido, com uma estrutura profissional, boa segurança, SEO técnico correto, documentação, políticas aplicáveis, direitos de uso dos recursos e sem pendências óbvias que possam me causar problemas no futuro.
Faça a pesquisa, a auditoria e as implementações de forma cuidadosa. Não quero que você apenas diga o que eu deveria fazer — faça o que puder diretamente no projeto, teste, documente e me entregue um relatório honesto sobre o que realmente foi concluído e o que ainda exige atenção.

---

18. Proteção de chaves, secrets, credenciais e prevenção contra invasões
Faça uma auditoria específica e profunda para identificar e corrigir qualquer possibilidade de exposição de credenciais, chaves, secrets, dados internos ou configurações que possam ser exploradas por terceiros.
Quero que você trate essa etapa como prioridade, especialmente porque o projeto poderá ser publicado e vendido.
18.1 — Proteção de chaves e credenciais
Procure em todo o projeto por:

* API Keys.
* Tokens de acesso.
* Secrets.
* Senhas.
* Credenciais de banco de dados.
* Chaves privadas.
* Tokens OAuth.
* Webhook secrets.
* Credenciais de serviços externos.
* Tokens de bots.
* Chaves de serviços de IA.
* Credenciais SMTP.
* Arquivos de configuração sensíveis.
* URLs de conexão com credenciais embutidas.
* Certificados e arquivos privados.
* Qualquer dado que permita acesso a contas, serviços ou infraestrutura.

Verifique não apenas os arquivos principais, mas também:

* Frontend.
* Backend.
* Arquivos de configuração.
* Arquivos `.env`.
* Arquivos de build.
* Scripts.
* Logs.
* Commits e histórico do Git, quando acessíveis.
* Documentação.
* Arquivos de teste.
* Docker e containers, se houver.
* CI/CD.
* Source maps.
* Diretórios públicos.
* Arquivos gerados e distribuídos na build.

18.2 — Secrets no frontend
Garanta que nenhuma chave privada, senha, token privilegiado ou credencial que deveria ser secreta esteja sendo enviada ao navegador.
Considere que tudo que estiver no frontend pode ser inspecionado pelo usuário, incluindo:

* Código JavaScript compilado.
* DevTools.
* Network requests.
* Source maps.
* HTML.
* Arquivos estáticos.
* LocalStorage.
* SessionStorage.
* IndexedDB.
* Headers e respostas das APIs.

Nunca considere minificação, obfuscation ou esconder código uma proteção suficiente para credenciais.
Identifique todas as variáveis de ambiente utilizadas no frontend e determine quais podem ser públicas e quais precisam obrigatoriamente permanecer no servidor.
18.3 — Variáveis de ambiente
Organize corretamente as variáveis de ambiente.

* Retire secrets hardcoded do código.
* Utilize variáveis de ambiente para credenciais.
* Crie ou atualize um `.env.example` com apenas os nomes das variáveis e valores fictícios ou vazios.
* Garanta que `.env`, `.env.local` e arquivos que contenham credenciais reais não sejam enviados ao Git.
* Verifique `.gitignore`.
* Evite que variáveis privadas sejam incluídas na build do frontend.
* Documente quais variáveis são públicas e quais são exclusivamente server-side.
* Valide as variáveis necessárias na inicialização da aplicação.
* Evite que erros de configuração exibam secrets.

Não coloque valores reais no `.env.example`, documentação, relatórios ou commits.
18.4 — Git e histórico
Verifique se alguma credencial já foi adicionada ao Git, mesmo que tenha sido removida posteriormente do código atual.
Analise:

* Arquivos rastreados indevidamente.
* Commits antigos.
* Configurações.
* Arquivos excluídos que ainda possam existir no histórico.
* Secrets em branches, caso acessíveis.
* Arquivos que foram commitados por engano.

Se encontrar credenciais expostas anteriormente, não considere que apagá-las do código atual resolveu o problema.
Informe quais credenciais precisam ser revogadas ou rotacionadas. Não reescreva o histórico Git nem remova commits de forma destrutiva sem autorização.
18.5 — APIs e backend
Verifique se o backend está protegido contra acesso indevido.

* Não confie nas validações do frontend.
* Valide todos os dados recebidos no servidor.
* Verifique autenticação e autorização em cada endpoint que exigir.
* Evite endpoints que exponham dados desnecessários.
* Não permita que usuários acessem dados ou recursos de outras contas sem autorização.
* Verifique permissões e papéis.
* Evite mass assignment.
* Evite respostas que revelem detalhes internos.
* Proteja endpoints administrativos.
* Analise rate limiting e abuso automatizado.
* Verifique CORS e configure apenas origens realmente necessárias.
* Proteja rotas contra acesso direto não autorizado.
* Analise mecanismos contra CSRF quando aplicáveis.
* Evite confiar em IDs enviados pelo cliente sem verificar permissões.
* Proteja operações críticas e alterações de dados.

18.6 — Banco de dados e armazenamento
Audite a segurança do banco de dados e serviços de armazenamento.

* Credenciais fortes e protegidas.
* Privilégios mínimos necessários.
* Evitar acesso público indevido.
* Verificar permissões de leitura e escrita.
* Evitar exposição de dados pessoais.
* Verificar regras de acesso.
* Revisar políticas de storage.
* Verificar backups e sua proteção.
* Evitar conexões desnecessariamente expostas.
* Proteger contra SQL Injection.
* Verificar se tabelas ou coleções podem ser acessadas sem autorização.
* Não utilizar contas administrativas para operações comuns da aplicação, quando puder utilizar permissões mais restritas.

Se houver Supabase, Firebase ou outro serviço semelhante, audite especificamente as regras de segurança, policies, permissões e configurações públicas.
18.7 — Headers e proteção do navegador
Verifique e configure, quando compatíveis com a aplicação:

* Content-Security-Policy (CSP).
* Strict-Transport-Security (HSTS), quando o domínio estiver configurado para HTTPS.
* X-Content-Type-Options.
* Referrer-Policy.
* Permissions-Policy.
* Proteções contra clickjacking por CSP frame-ancestors ou mecanismos compatíveis.
* Cookies com HttpOnly, Secure e SameSite, quando apropriado.

Evite configurações que apenas aparentem segurança, mas não protejam efetivamente.
Não aplique políticas excessivamente restritivas sem testar se elas quebram scripts, imagens, fontes, APIs ou integrações legítimas.
18.8 — Proteção contra ataques e abuso
Avalie os riscos de:

* Brute force.
* Credential stuffing.
* Spam.
* Bots.
* Abuso de formulários.
* Rate abuse.
* XSS.
* CSRF.
* SQL Injection.
* Path traversal.
* Upload malicioso.
* Enumeração de usuários.
* Vazamento de informações.
* Acesso indevido.
* Manipulação de parâmetros.
* Redirects maliciosos.
* Abuso de APIs.
* DoS por recursos ou requisições excessivas, dentro das medidas que podem ser implementadas pela aplicação.

Implemente proteções adequadas ao contexto, sem adicionar mecanismos desnecessários ou prejudicar usuários legítimos.
18.9 — Dependências e supply chain
Verifique se as bibliotecas utilizadas possuem vulnerabilidades conhecidas.

* Analise dependências diretas e indiretas.
* Verifique versões vulneráveis.
* Identifique dependências abandonadas ou suspeitas.
* Analise scripts de instalação quando houver motivo para preocupação.
* Utilize ferramentas de auditoria disponíveis no ecossistema.
* Corrija vulnerabilidades relevantes sem atualizar cegamente todas as dependências.
* Verifique se os lockfiles estão presentes e consistentes.
* Evite dependências desnecessárias.
* Considere mecanismos de verificação de dependências no processo de desenvolvimento.

18.10 — Prevenção de vazamentos
Verifique se o projeto pode revelar informações internas por meio de:

* Mensagens de erro.
* Stack traces.
* Logs.
* Debug mode.
* Source maps publicados indevidamente.
* Arquivos de configuração.
* Diretórios públicos.
* Metadados.
* Respostas de API.
* Informações de infraestrutura.
* Versões de serviços.
* Dados pessoais.
* Backups acessíveis.

Configure o ambiente de produção para não revelar detalhes técnicos desnecessários.
18.11 — Ferramentas de verificação
Utilize ferramentas adequadas e seguras para auditar o projeto, quando disponíveis, como:

* Auditoria de dependências do gerenciador utilizado.
* Secret scanning.
* SAST.
* Análise de configuração.
* Verificações de segurança automatizadas.
* GitHub Security, Dependabot ou recursos equivalentes, quando disponíveis.
* OWASP ZAP em testes autorizados e controlados, quando adequado.

Não execute testes invasivos em sistemas de terceiros nem faça alterações na infraestrutura externa sem autorização.
18.12 — Correção de credenciais expostas
Caso encontre uma chave ou credencial exposta:

1. Identifique o tipo de credencial e onde ela aparece.
2. Verifique o nível de acesso e o impacto potencial.
3. Remova a exposição do projeto atual.
4. Determine se a credencial precisa ser revogada ou rotacionada imediatamente.
5. Verifique se a remoção de permissões ou a substituição da credencial é necessária.
6. Identifique se o histórico do Git, builds ou arquivos distribuídos também contêm a credencial.
7. Documente o problema e as medidas necessárias.

Não tente reutilizar, testar ou acessar serviços externos usando credenciais encontradas sem autorização.
18.13 — Checklist final de segurança
Ao terminar, confirme e documente:

* Nenhuma credencial privada hardcoded encontrada, ou pendências devidamente identificadas.
* Secrets fora do frontend.
* `.env` protegido e ignorado pelo Git.
* `.env.example` sem credenciais reais.
* APIs com validação e autorização adequadas.
* Banco de dados com permissões revisadas.
* Endpoints sensíveis protegidos.
* Configuração de produção revisada.
* Headers de segurança avaliados.
* Dependências auditadas.
* Logs sem secrets.
* Arquivos públicos revisados.
* Histórico Git analisado, quando possível.
* Credenciais potencialmente comprometidas identificadas para rotação.
* Build de produção verificada quanto a informações sensíveis.

Importante: não declare o site seguro apenas porque não encontrou uma API key em uma busca textual. Analise a arquitetura, o fluxo de autenticação, as permissões, os serviços externos, o build e as configurações. Seja honesto sobre os limites da auditoria e os riscos que não puder verificar.
