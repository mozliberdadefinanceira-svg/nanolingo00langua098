## Voz Sulafat — Classes 2 a 7 (pedido atual)
  - Retoma de 11/12/2026: nove lotes novos (20–28) guardados, 52,3 minutos e 2,849 créditos de geração; todos reproduzidos online e por Blob offline. O serviço recusou o lote 29 por falta de créditos; nenhuma tarefa ficou a correr.
- [x] Gerar apenas as gravações Sulafat das Classes 2–7, reutilizando falas já gravadas da 1ª Classe; não alterar as Classes 8–24.
  - 37/37 lotes gerados e guardados no CDN deste projeto, aproximadamente 193 minutos e 10,523 créditos de geração (5,493 + 2,849 + 2,181). Os oito últimos (29, 30, 32–37; 39,9 minutos) foram gravados em 11/12/2026 a partir do plano aprovado, sem repetir lotes; os oito ficheiros respondem com áudio no servidor de pré-visualização. Falta medir estes oito lotes e os 17–19.
- [ ] Integrar os áudios no ensino, prática, exercícios, provinha e palavras de passagem; conservar o currículo e a 1ª Classe.
- [ ] Verificar cobertura, reprodução e conservação offline antes de marcar o pacote como concluído.
  - [x] Vinte e nove ficheiros reproduzidos online e por Blob local sem internet; três testes do levantamento passam. Isto verifica os ficheiros, não as aulas ainda sem integração.
  - [ ] Rever 113 diferenças sinalizadas em 17 lotes medidos e medir os lotes 17–19 já gravados; detalhes e medições guardados em `docs/validation/sulafat-classes-two-seven-review.json`. Não são 113 erros confirmados da gravação.

## Voz Sulafat — Classes 8 a 16 e escuta dos exames B1/B2 (pedido de 11/12/2026)
- [ ] Gravar em Sulafat as falas das Classes 8–16 e as 36 linhas de escuta dos exames B1/B2 que hoje usam a voz do navegador.
  - Levantamento: 115 aulas, 2.773 falas novas, 41 lotes, cerca de 168 minutos. Custo autorizado pelo dono em 11/12/2026.
  - 22/41 lotes gravados e guardados no CDN deste projeto (01–22, explicações em português; 98,6 minutos; 5,376 créditos), todos abrem como áudio. O serviço recusou o lote 23 por falta de créditos; nenhuma tarefa ficou a correr.
  - Faltam 19 lotes: 23–30 (português) e 31–41 (inglês das aulas e escuta dos exames B1/B2). Não voltar a gerar 01–22. Textos em `docs/validation/sulafat-classes-eight-sixteen-batches.json`, trabalhos em `sulafat-classes-eight-sixteen-jobs.json`; os lotes 31–41 usam a instrução de inglês americano em ritmo conversacional.
- [ ] Integrar estas gravações nas aulas 8–16 e na escuta dos exames, depois de medidas e revistas.
- [x] Verificar o ritmo do inglês nas gravações (pedido do dono, 11/12/2026): inglês americano nativo, nunca lento.
  - Medição automática (sílabas por segundo de fala, sem escuta humana): 1ª Classe aprovada 4,9; lotes ingleses 2–7: 31–33 e 37 ≈ 4,4–4,6; 34–36 ≈ 4,0–4,2; inglês dentro das explicações ≈ 4,7. Nenhum lote foi gravado em modo lento; não existem gravações lentas separadas.
  - Lotes ingleses 8–16 e exames (31–41) gravados com instrução explícita de ritmo conversacional americano; medir ao terminar.
  - [ ] Na integração das Classes 2–16, alargar a regra que hoje só protege a 1ª Classe: o inglês gravado nunca é abrandado pelo ritmo "calmo"; só os botões de ouvir devagar abrandam.

## Próximas tarefas do dono — após B1/B2, nesta ordem
- [x] Executar testes das habilidades 8–24: 27 testes novos passam; 83 ecrãs abrem sem erros; leitura, escrita/mediação/conversa com IA real, rascunho após recarga e temporizador/limite de 800 palavras do projeto verificados.
- [x] Transcrever e comparar os 313 ficheiros Sulafat restantes, sem áudio novo: 300 correspondências ≥85%, 13 diferenças sinalizadas em docs/validation/sulafat-class-one.md.
- [x] Atualizar os itens de habilidades 8–12 e 13–15, que já foram construídos.
- [x] Manter os exames C1/C2 sem alterações.

## Exames B1 e B2 — pedido do dono (sem publicar)
- [x] Quatro partes com matéria das Classes 8–12 e 13–16; escuta/leitura sem IA, escrita/mediação com respostas livres e IA.
- [x] Regras: 80% por parte, 85% geral; defesa IA por voz com 90%; duas horas de espera; três tentativas pagas por dia; fechamento da defesa aprovada.
- [x] Certificado reutilizável com PDF, partilha WhatsApp e código público; emissão protegida depois da defesa aprovada.
- [x] Verificar aprovação/reprovação e espera na UI, escrita/mediação com IA real nos dois níveis, bloqueios diretos 13/17, defesa simulada (89% rejeitados / 90% aprovados) e certificados/PDF/verificação pública. 107 testes focados passam; suite completa: 920 passam, 1 legado suspenso.
- [ ] Confirmar conversa audível da defesa por voz: ticket e sessão criados, mas o ambiente de teste não ligou a mídia (Voice media did not connect); precisa de chamada no navegador do dono. Não publicar.

## Cópia fiel para este projeto (a partir do ZIP do GitHub)
- [x] Código, páginas, testes, scripts, notas e esta lista de pendências copiados sem alterações.
- [x] Base de dados recriada com as 10 migrações originais, idênticas; armazenamento de comprovativos e imagens de pagamento criado vazio.
- [x] Copiadas as 422 imagens e áudios (306 MB) para este projeto, com os mesmos endereços e tamanhos conferidos.
- [ ] Atribuir administrador depois que mozliberdadefinanceira@gmail.com criar conta neste projeto.
- [ ] Reintroduzir dados de pagamento (M-Pesa, e-Mola, banco, Pix) e preços em Administração › Pagamentos: o ZIP não traz dados.
- [ ] Importar alunos, progresso e pagamentos antigos: precisa de exportação das tabelas do projeto original.
- [ ] Todas as pendências abaixo vieram do projeto original e continuam abertas tal como estavam.

## Documento oficial do currículo
- [x] Guardar no projeto o currículo oficial enviado pelo dono, cópia exata: `docs/nanolingo-curriculo-completo.md`.

## Retoma das pendências recentes
- [x] Âmbito corrigido pelo dono: finalizar somente aulas 6.1/9.1, banco de palavras, diagnóstico do som e acesso temporário; não repetir Classes 13–15 nesta atualização.
- [x] Confirmar ajudas das aulas 6.1/9.1, pausa/retoma e banco no livro após recarregar, em telemóvel e computador; toques repetidos não aumentam encontros.
- [x] Reproduzir a palavra water com gravação real: eventos loadedmetadata → seeked → playing confirmados, sem erros. A falha anterior não se reproduziu; não há causa confirmada nem alteração global do áudio.
- [x] Conferir e remover o acesso temporário dos dois alunos de teste identificados: o anterior já não existia; removido o acesso criado nesta retoma, com contagem final de zero registos.

## Currículo v6 — Classes 2 a 12 (aulas ativas; sem publicar)
- [x] Ler currículo enviado; manter a 1ª Classe intacta e reutilizar o seu formato.
- [x] Classes 2 e 3: conteúdo e percurso guiado integrados; aulas 2.1 e 3.1 percorridas até à conclusão com voz simulada.
- [x] Não gerar novas gravações Sulafat por decisão do dono; usar voz do aparelho por agora.
- [x] Classes 4–7 revistas contra o documento e ativadas (4: 21 aulas, 5: 20, 6: 28, 7: 39).
- [x] Classes 8–12 escritas e ativadas só com os temas do documento (8: 15 aulas, 9: 15, 10: 18, 11: 12, 12: 14); aulas antigas das Classes 2–10 já não aparecem.
- [x] Regra do dono: nenhuma aula fora do currículo/documentação; títulos das Classes 2–12 conferidos com o documento.
- [x] Faixas de habilidades 8–12 construídas: leitura/escrita, escuta longa da 10ª, mediação e conversa com correção; exame B1 de quatro partes e defesa/certificado implementados e testados (conversa audível depende do navegador do dono).
- [x] Palavras de passagem tocáveis nas Classes 4–12 e banco com contagem: 8 testes das regras passam, incluindo união do progresso e isolamento entre contas. Aulas 4.1/6.1/9.1 verificadas com tradução/pista visual/contexto, pausa/retoma, toques repetidos e livro após recarregar; gravação real de water reproduzida sem erros. Corrigido o singular “1 encontro”; som anterior não reproduzido, causa não confirmada. Voz/microfone físicos não verificados.
- [ ] Testar com voz real no telefone; gravações Sulafat das classes novas só quando o dono pedir.

# NanoLingo — expansão da trilha

## Exercícios, exame e defesa oral — somente Classe 1 (sem publicar)
- [x] Confirmar âmbito: somente Classe 1; Classes 2–10 mantêm avaliações e exames atuais.
- [x] Substituir avaliações por exercícios mistos e exigir conclusão + 85% para desbloquear.
- [x] Criar três fases de exame local, sem pronúncia e com limites de repetição.
- [x] Implementar defesa IA por voz, avaliação de conteúdo, 90% e espera de 2h protegida.
- [x] Alterar espera após reprovação para duas horas e recomendar revisão dos temas/exercícios.
- [x] Encerrar definitivamente a defesa aprovada para impedir novas chamadas pagas; exercícios e exame continuam repetíveis.
- [x] Testar regras, exercícios 1/2 e três fases completas autenticadas com fala simulada e áudio real; preservar as aulas Sulafat.
- [ ] Validar conversa audível da defesa, prazos e personagens de ponta a ponta: ligação de voz no ambiente de teste não chegou a criar uma sessão; requer chamada real na pré-visualização, sem publicar.

## Correção da sequência de voz da Classe 1
- [x] Gravar em Sulafat a instrução completa “Escuta e repete depois de mim. O microfone abre automaticamente.” e completar 38 textos portugueses ausentes (59 chaves em pt-PT/pt-BR); todos transcritos e validados, com correções nas falas incompletas ou trocadas.
- [x] Exigir áudio concluído antes da captura na prática, exercício e provinha; falhas permitem repetir áudio, nunca abrir microfone silencioso.
- [x] Remover texto de segurança da provinha e testar sequência, repetição e transição entre perguntas nos dez temas.

## Amostra isolada Good morning
- [x] Criar /amostra-good-morning com quadro branco animado, mão seguindo o traço, nascer do sol, personagens e legendas pelo relógio do áudio; aulas intactas.
- [x] Reutilizar apenas trechos da Ava enviada, português calmo aprovado e inglês restaurado ao ritmo normal; nenhuma mudança global de voz.
- [x] Áudio de 22 s / 223 KB guardado localmente; 4 testes passam, computador/telemóvel sem erros ou overflow, pausa sincronizada e recarga com downloads de áudio bloqueados.
- [ ] Reabertura totalmente offline no app instalado do domínio: aguarda deploy e teste físico, pois a pré-visualização não registra o worker.

## Offline no domínio Cloudflare
- [x] Gerar sw.js e Workbox na pasta pública real do deploy (dist/client no Lovable, .output/public fora), antes do catálogo de arquivos do servidor; cabeçalhos de atualização para sw.js.
- [x] 24 testes passaram; geração real de sw.js/Workbox verificada e conta temporária standalone manteve três recargas e abriu a aula com serviços online bloqueados. Worker real no domínio ainda depende de deploy; pré-visualização não o registra.
- [ ] Confirmar atualização no domínio publicado; depende de novo deploy Cloudflare.

## Identidade NanoLingo e sessão persistente
- [x] Substituir também o favicon.ico antigo pelo mascote NanoLingo.
- [x] Restaurar imediatamente a conta guardada, sem página de vendas intermédia nem logout por verificação transitória.
- [x] Testar recarregamento autenticado (3 recargas sem página de vendas) e conservar a limpeza de dados apenas na saída explícita.

## Instalação e reabertura offline (Ducma005x)
- [x] Corrigir páginas offline e conservar acesso local da conta sem chamadas bloqueantes à rede.
- [x] Convidar a instalar após as perguntas e antes do WhatsApp, com instalação nativa/iOS e opção de pular.
- [x] Manter convite no topo do navegador e sugerir instalação ao iniciar, sem barreiras no aplicativo instalado.
- [x] 483 testes passaram; conta temporária verificou perguntas → instalação → WhatsApp, convite no navegador, entrada direta standalone simulada e navegação sem internet; computador e instruções iOS sem overflow. Worker gerado isoladamente com a configuração real abriu/recarregou rota não visitada offline.
- [ ] Reabertura real no telemóvel instalado: aguarda publicação e telefone físico; pré-visualização não registra worker e não oferece instalação nativa real.

## Targeted storage security finding
- [x] Load and fix only `lov_db_storage_objects_owner_unbound_v1_2a56cdb9d6d605d7`.
- [x] Remove broad student reads, preserve authenticated signed checkout images, verify direct access is denied, and mark the finding resolved; no other finding changed.

## Áudios prontos das aulas e boas-vindas
- [x] Gerar 5.408 trechos bilingues reais em 39 coleções, sem depender do motor de voz do aparelho.
- [x] Reproduzir automaticamente as explicações das aulas e as boas-vindas no primeiro toque, com alternativa segura.
- [x] Verificar aula, pronúncia, boas-vindas e dois turnos automáticos de microfone no navegador com conta temporária; 280 testes passam, sem teste em Android físico.

## Ritmo falado e microfone no Android
- [x] Corrigir fallback português pt-BR e recuperação sem saltar explicações.
- [x] Ensinar inglês → significado → repetir inglês → microfone → elogio → compreensão em português, com transições curtas.
- [x] Testar falhas de voz e verificar a aula autenticada com motores simulados; 268 testes passam, microfone abre 13–21 ms após a fala, sem teste em Android físico.

## Organização administrativa
- [x] Separar saques pendentes do histórico e filtrar por país e período.
- [x] Filtrar alunos por contas de hoje, ontem ou desta semana, mantendo país em destaque.
- [x] Destacar pagamentos pendentes no topo e ligar às solicitações.
- [x] Testar regras de filtragem e verificar o painel autenticado; 263 testes passam.

## Layout sem rolagem
- [x] Compactar autenticação e escolha de país, sem mascote inicial e sem rolagem.
- [x] Adaptar lição e sessão prática a uma única tela, mantendo voz e controlos.
- [x] Verificar autenticação e lição em celular e computador, sem overflow vertical; 257 testes passam.

## Comprovativos e acesso temporário
- [x] Liberar o plano temporariamente após envio e tornar aprovação/rejeição atómicas e protegidas.
- [x] Pedir motivo de rejeição, avisar o aluno e oferecer WhatsApp de suporte.
- [x] Testar envio de ficheiro, Básico temporário e aprovado, upgrade Avançado temporário, rejeição para Grátis e aviso com conta temporária; 248 testes passam.

## Partilha de progresso no WhatsApp
- [x] Adicionar mensagem com ofensiva, XP e convite pessoal nas comemorações, convites e Início.
- [x] Testar o link e verificar a partilha com uma conta temporária autenticada em computador e celular; lição concluída com voz simulada.

- [x] Destacar a escolha do país antes do cadastro, com bandeiras e avanço para o formulário.
- [x] Fixar bandeira/prefixo no celular e limitar os dígitos pelo país, com testes.
- [x] Confirmar no acesso e no fluxo real que o progresso continua sincronizado na nuvem.

- [x] Cápsula local da própria voz, comparação antes/depois e gestão das gravações.
- [x] Reações afetivas e animadas do NanoLingo nas lições e jogos.
- [x] Baús surpresa por vitória, combo e recorde, com coleção no Livro B2.
- [x] Testar regras (158 testes) e verificar gravação, comparação, exclusão, combo, recorde e coleção persistente no navegador; captação com microfone sintético, sem teste em telefone físico.

- [x] Corrigir áudio automático e botões na etapa de significado em português, com idioma regional e testes.
- [x] Apresentar telas e botões apenas na primeira utilização, com áudio português e destaques visuais; manter orientação falada em cada etapa das lições sempre.

- [x] Criar 10 módulos progressivos com 60 lições e 360 expressões reais, priorizando inglês americano nos áudios e expressões.
- [x] Acrescentar contexto de uso às lições e melhorar a apresentação da trilha.
- [x] Adaptar exames aos módulos maiores, mantendo desbloqueio, recuperação e 80% de acerto.
- [x] Atualizar minijogos para usar o vocabulário ampliado.
- [x] Testar regras, navegação, lição avançada e exame completo no navegador.
- [x] Tornar as lições ativas por voz, com cartões claros, confirmação da fala e sem introduções passivas.
- [x] Destacar o idioma exigido junto ao microfone com símbolos fixos.
- [x] Manter o ensino na mesma palavra até acertar, com tolerância de pronúncia; testes continuam avançando após erro.
- [x] Adicionar guia fonético aproximado, áudio normal/pausado e destaque sincronizado das palavras.
- [x] Testar as regras e o fluxo no navegador, com áudio simulado e respostas por teclado.
- [x] Classes (MZ) / Séries (BR), confirmação de respostas quase certas e 2 tentativas por exercício.
- [x] Criar objetos pessoais com quatro itens iniciais, fotos, tradução editável, voz e guia fonético.
- [x] Adicionar aquecimento diário e misturar 1–2 objetos pessoais nas práticas.
- [x] Substituir números das subetapas por temas nomeados em toda a navegação.
- [x] Bloquear o tema seguinte após tropeços até uma rodada de confirmação com 100% sem ajuda.
- [x] Testar regras e fluxos novos no navegador e guardar as alterações.
- [x] Corrigir artigos e transcrições próximas de palavras curtas, com alternativas pessoais separadas por idioma.
- [x] Validar reconhecimento no aquecimento e nas lições com voz simulada e executar todos os 67 testes.
- [x] Tolerância fonética, jogos com curva fácil e revanche, botão Limpar erros, foto opcional, fim de lição suave.
- [x] Modo Diálogo com 4 cenários guiados por voz, sugestões, XP e progresso.
- [x] Diagnóstico fonético por sílaba com dicas nas lições, diálogos e revisão.
- [x] Repetição espaçada local e explicações "Porquê?" por regras, sem IA.
- [x] Missão inicial de vitória, espelho de voz, sons de conquista, combo de fala, tempo falado hoje, jogos casuais de 60s, tom caloroso.
- [x] Celebração ao fim de lições/vitórias com convite "mais 60 segundos" e frases acolhedoras.
- [x] Polimento: feedback sonoro/visual instantâneo em todos os exercícios e jogos, sensação de conquista contínua.
- [x] Integrar a arte oficial em três recortes transparentes, boas-vindas e livro B2 com vocabulário, notas locais e regras.
- [x] Mostrar o mentor nas práticas, combos, celebrações e revisão vazia; verificar em tema claro/escuro, celular e computador. Áudio verificado por chamada en-US, não por escuta real.

- [x] Manter todas as falas de acolhimento e orientação em português, aguardar o carregamento de vozes portuguesas e avisar quando não instaladas; testes e fluxo no navegador com áudio simulado em pt-PT/pt-BR.

## Administração
- [x] Resumos completos, tabela, pesquisa e filtros por país, Classe e atividade.
- [x] Acesso total liberado/gratuito com ação direta por aluno e proteção de administrador.
- [x] Registar acessos na nuvem sem alterar a sincronização do progresso.
- [x] Validar regras, segurança e fluxo do painel: 184 testes, liberação/revogação persistente e proteção contra promoção própria.
- [x] Manter acesso liberado apenas como marcação, sem bloquear prática gratuita.
- [x] Designar mozliberdadefinanceira@gmail.com como administrador — conta confirmada e papel admin atribuído em user_roles.

## Ducma008x
- [x] Automatizar fala, abertura do microfone, acertos e novas tentativas nas lições, com alternativas manuais e pausa.
- [x] Articular em 2D boca, olhos, cabeça, braços e pernas da arte oficial, junto ao microfone; movimento da boca acompanha eventos de fala, não fonemas individuais.
- [ ] Perfil/três quartos verdadeiro — aguarda vista oficial lateral ou modelo 3D; a imagem frontal atual não contém essa vista.
- [x] Validar turnos, recuperação, cancelamento e apresentação: 209 testes; lição autenticada completa com 32 respostas, vitória e progresso após recarregar, em voz simulada. Microfone/áudio em telefone físico não verificados; permissões e desbloqueio inicial do navegador continuam necessários.
- [x] Isolar progresso, objetos e cápsulas por conta e limpar dados no logout.
- [x] Reforçar campos obrigatórios do cadastro e destacar administração para administradores.
- [x] Simplificar o início e recolher a trilha completa numa consulta opcional.
- [x] Destacar a arte oficial de corpo inteiro no cadastro, boas-vindas e vitórias.
- [x] Testar isolamento e validar os fluxos no navegador: 198 testes; conta temporária, gravação sintética, persistência e limpeza no logout, link/painel de administrador e lição completa com progresso recuperado.
- [x] Dar ao NanoLingo espaço de respiro, fundo limpo e presença confiante sem alterar a arte oficial.
- [x] Mãos-livres por padrão: 1 toque para começar, microfone automático, feedback falado e avanço sozinho em lições, treinos, revisão, exames e diálogos.
- [x] Papel de administrador para mozliberdadefinanceira@gmail.com.
- [x] Guias falados nas telas principais com pausar/repetir.
- [x] Convidar amigos: código, link, copiar/partilhar e lista de convidados (pontos pausados).
- [x] Saudação do NanoLingo (balão + voz): primeiro acesso, regresso diário com progresso, regresso após dias ausente; pausar/fechar.

- [x] Lesson audio plays automatically on entry (no tap to hear, speak or continue); fully hands-free word → meaning → mic → praise → next
- [x] Fix stuck microphone (lease/busy) and mute speech (simpler tutor utterances)

## Definições e planos abertos
- [x] Mostrar Básico e Avançado abertos após a Classe 10, antes do idioma de apoio, com vantagens, preços e pagamento.
- [x] Remover o atalho separado “Planos e pagamento” das definições.
- [x] Substituir os controlos confusos por botões diretos para ativar/desativar a voz e as orientações faladas.
- [x] Verificar a página autenticada em celular e computador e executar os testes relevantes.

## Início automático das aulas
- [x] Verificar e corrigir a fala imediata da instrução, significado e pedido de repetição ao começar, mantendo o fluxo sem cliques.
- [x] Testar a sequência de áudio e microfone no navegador e executar os testes de voz; 264 testes passam.

## Hierarquia visual na tela de aprendizagem
- [x] Palavras em inglês e português como destaque absoluto (tipografia gigante), botão "Ouvir" compacto e discreto abaixo da palavra.
- [x] Bloco principal centrado vertical e horizontalmente, sem vazio entre cartões e a zona do microfone, equilibrado em celular e computador.
- [x] Verificar a tela autenticada em celular e computador e correr os testes da lição.
- [x] Cartões empilhados: inglês em cima, português embaixo, palavras grandes; botões de áudio de tamanho natural; conjunto centrado.

## Mentor de Bolso (didática)
- [x] Cenas práticas do dia a dia (cumprimentar alguém, trabalho, quotidiano) no lugar de frases soltas.
- [x] "Dica de ouro": uma única frase curta e direta (formal vs informal, proximidade).
- [x] Áudio claro com pronúncia nativa, com opção normal e lenta.
- [x] Prática ativa e dinâmica logo a seguir à dica.

## Pendente
- [ ] Passo "Agora diz o significado" não pôde ser aberto no browser de teste (sem microfone real no ambiente); layout verificado só por código, com a mesma regra de tamanho dos cartões principais.
- [x] Pedido de admin para ducma0019x@gmail.com cancelado pelo dono; manter apenas Moz Liberdade Financeira.
- [x] Voz pt consistente, microfone mais tolerante
- [x] Espaçamento do painel e Definições

## Primeiro acesso
- [x] Primeiro acesso mostra só o botão de começar a aprender; o resto aparece depois da primeira lição.

## Frases ligadas — atualização isolada
- [x] Acrescentar 108 frases ligadas aos 54 temas dos níveis 2 a 10, só com vocabulário ensinado na própria aula.
- [x] 140 testes de frases, currículo e narração passam; aula 2.2 autenticada concluída em 36 turnos no ecrã de telemóvel com voz simulada, frases finais nos dois sentidos e conclusão persistida. Voz e outros itens pendentes inalterados; teste antigo de teclado falha também isoladamente e fica fora desta atualização.

## Início por nível e promoção individual
- [x] Posicionar cada escolha de boas-vindas na lição 1.1, 1.5, 2.1 ou 4.1, abrir as anteriores para consulta e aplicar a degustação gratuita correta.
- [x] Sortear e fixar preços de 5 em 5 MT apenas para contas diretas, com cronómetro de 10 horas e preços normais após o fim.
- [x] Mostrar a promoção nos planos e no bloqueio, usar o preço individual no pagamento e explicar validade/upgrade nos cartões.
- [x] Testar regras de início, degustação e preço; cadastro público verificado em telemóvel sem erros. O teste antigo de teclado continua a falhar, sem alterações nesta atualização.
- [ ] Verificar cadastro → boas-vindas → lição/bloqueio → preço no pagamento com conta autenticada; bloqueado por duas falhas do serviço de contas temporárias (mint session/create test user).

## Acesso do administrador e voz humana
- [x] Liberar o plano Avançado e abrir todas as Classes para mozliberdadefinanceira@gmail.com, preservando o progresso das lições.
- [x] Priorizar os áudios humanos pré-gravados também em português, com alternativa apenas para textos sem gravação; 34 testes e reprodução real do MP3 verificados no navegador móvel.

## Pacote de nível, WhatsApp e gestão flexível
- [x] Conteúdo inicial de jogos e prática diária pela classe escolhida, sem objetos iniciais não praticados.
- [x] WhatsApp opcional no fim das boas-vindas, edição posterior e acompanhamento detalhado com mensagens editáveis no admin.
- [x] Pagamento negociado com comissão opcional, registros atômicos e acessos temporários ou por faixa de aulas.
- [x] 82 testes direcionados aprovados; cadastro/WhatsApp, jogo e aquecimento Classe 4, pagamento real de teste 100 MT sem comissão, degustação 7 dias e faixa 4.2–4.4 verificados no navegador autenticado em telemóvel e computador. A suíte geral aprovou 448 testes e manteve uma falha antiga de teclado em session.test.tsx, fora deste pacote.

## Página de venda NanoLingo
- [x] Criar página pública com vídeo, mascote original, ondas e contagem até 2027.
- [x] Mostrar preços administrativos MT/R$ por 90 dias e preservar convites/cadastro/login.
- [x] 11 testes passaram; página móvel/desktop sem overflow, vídeo automático, preços reais, convite, login e cadastro real verificados; aluno autenticado abre o painel.

## Proteção do código de convite
- [x] Preservar convite ao alternar login/cadastro e impedir edição de código recebido pelo link.
- [x] 14 testes passaram; alternância, recarregamento e cadastro real enviando código original verificados; entrada manual sem link preservada.

## Migração para este projeto
- [x] Código, páginas, banco, armazenamento, áudios e imagens recriados.
- [ ] Atribuir administrador depois que mozliberdadefinanceira@gmail.com criar conta aqui.
- [ ] Reintroduzir dados de pagamento (M-Pesa, e-Mola, banco, Pix) em Administração › Pagamentos.
- [ ] Importar alunos/progresso antigos se forem exportados.

## Áudio gravado e aulas sem dados móveis
- [x] Atualização pedida pelo dono: Francisca nas 15 orientações e pacote offline preparado, sem novas gravações Sulafat; aluno autenticado confirmou os 329 ficheiros da 1ª Classe e dez novos áudios no cache, com Francisca reproduzida por Blob local sem internet. 61 testes passaram, um teste legado já suspenso; publicação/teste físico seguem separados abaixo.
- [x] Remover voz sintética e gravar abertura, transição, bandeiras e feedback; velocidades lentas usam áudio real com tom preservado.
- [x] Remover gravação/auto-confirmação offline obrigatória, preservando reconhecimento local quando disponível e teclado quando não existe.
- [x] Descarregar e conservar as 42 coleções (~216 MB) após cadastro/login, com retoma online; preparar página da primeira aula e mascote antes de abrir.
- [x] Manter guia legível em todas as etapas/exercícios com dicionário fonético para as dez classes.
- [x] Microfone manual por padrão, alternância automática; conta temporária abriu primeira aula só depois de desligar a rede, ouviu áudios locais a 0,6/0,78/1×, respondeu e avançou com reconhecimento simulado, sem síntese.
- [x] As 15 orientações adicionais usam Francisca (jogos, modo sem microfone, aquecimento, objetos e cápsulas): regravadas as dez que usavam Ava, conservadas cinco gravações Francisca aprovadas; textos de `src/lib/pending-audio-prompts.json` intactos, duas etiquetas de português e tempos reais de palavras.
- [ ] Verificar reconhecimento/qualidade auditiva em telefone físico e reabertura offline na versão publicada: ambiente disponível é pré-visualização sem worker, microfone de teste simulado.

## Origens dos anúncios e parceiros
- [x] Registar visitas anónimas por origem e parceiro; associar cadastro sem alterar autenticação.
- [x] Acrescentar links Meta/TikTok copiáveis e relatórios diários privados para parceiros e administrador.
- [x] 36 testes passaram; cadastro real Meta, deduplicação de recarga, saída TikTok, cópia dos links, bloqueio de leituras diretas e relatório admin negado ao parceiro; painel admin e parceiro verificados em computador e celular com contas de teste.
- [ ] Aplicar e verificar no domínio: depende de novo deploy Cloudflare; históricos anteriores não são recuperados.

## Nova sala de aula da 1ª Classe
- [x] Substituir apenas os 10 temas da 1ª Classe por abertura falada, explicação completa, prática guiada e provinha por imagens/significado sem ajuda.
- [x] Ensinar uso, comparações e conversas de todas as expressões; incluir o artigo "a" no tema Objetos e manter singular/uma ocorrência por cartão.
- [x] Exigir aprovação para abrir o próximo tema, recuperar apenas os erros e agendar revisão curta noutro dia.
- [x] Validar 512 testes, recuperação completa e primeira aula/revisão no navegador móvel.
- [x] Preparar o pacote offline das novas narrações: 512 trechos da 1ª Classe em 329 ficheiros deste projeto; download prioritário antes das coleções antigas, com retoma e reprodução local; testes de catálogo, downloads e geração do worker passaram.
- [ ] Publicar e verificar a reabertura offline no telefone instalado: depende de publicação e aparelho físico; a pré-visualização não regista o worker.

## Estúdio visual dos 10 temas da 1ª Classe
- [x] Aplicar a legenda profissional palavra a palavra, com destaques, posições por cena e botão ligar/desligar.
- [x] Criar cenários vetoriais leves, desenho com mão/caneta, personagens reativos e transições para todos os temas.
- [x] Manter abertura, explicação, prática, provinha, recuperação, revisão e microfone inalterados; não alterar vozes.
- [x] Testar sincronização, controlos, percurso completo e apresentação móvel/desktop; 523 testes passaram, sem overflow ou erros de página.

## Professor e repetição autónoma — 1ª Classe
- [x] Acrescentar truques de memória ilustrados e orientação de pronúncia americana a todas as expressões e ao artigo a, sem mudar o currículo nem os acessos.
- [x] Inserir repetição de 5/7 segundos sem microfone, com tic-tac e sinal neutro; conservar pausa, replay e modo offline.
- [x] 530 testes passaram (um teste do pacote de voz continua suspenso); testes finais dos controlos passaram. Conta autenticada verificou relógio, pausa/replay, passagem à prática e resposta correta com rede desligada, sem erros/overflow em celular e computador. Áudio simulado: qualidade auditiva/reconhecimento físico não verificados; gravações novas excluídas do pedido e deploy Cloudflare ainda necessário.

## Plano de vozes e sincronização
- [x] Gravar Ava no ensino da 1ª Classe (português -22%, inglês normal), Francisca nos elogios/feedback fora do ensino e preservar Jenny nas falas de parceiros de conversa.
- [x] Alinhar legendas aos tempos reais de cada palavra, cenas ao relógio da gravação e tradução à expressão falada; pausa/replay/offline preservados.
- [x] Completar 56 falas de aprendizagem antes ausentes, 30 versões das orientações pendentes e 6 versões de orientações adicionais de missão/reconhecimento. Restantes classes conservam as gravações existentes; migração geral delas para Ava não foi feita nesta etapa da 1ª Classe.
- [x] 1.130 trechos em 25 coleções, aproximadamente 51 MB com suplementos; 538 testes passaram, nenhum intervalo de legenda inválido. Conta autenticada reproduziu Ava real, pausa/replay, tradução de Hello, áudio em cache offline e missão concluída sem síntese do navegador. Qualidade auditiva em telefone físico não verificada; novo deploy Cloudflare necessário.

## Aula 1 Tema 1 (Cumprimentos) — voz Sulafat
- [x] Voz única Sulafat (pt e en) só no Tema 1
- [x] Pausas dentro das frases
- [x] Card de destaque só em espaço vazio
- [x] Explicações curtas; pronúncia só em palavras difíceis
- [x] Sem pedido de instalação na pré-visualização (só no site publicado)

## Cumprimentos — prática, exercício e provinha
- [x] Compactar somente o Tema 1 e manter textos e microfone visíveis sem rolagem desnecessária.
- [x] Manter português calmo e tocar o inglês da prática em velocidade natural na voz Sulafat.
- [x] Criar exercício obrigatório inglês→português e português→inglês, com instruções únicas, ajuda opcional e repetição dos erros.
- [x] Misturar direções e frases combinadas na provinha sem ajuda, conservando as falas longas atuais.
- [x] Mudar as boas-vindas para “professora” apenas no Tema 1 e gravar as novas falas na Sulafat.
- [x] Testar regras e percurso autenticado em telemóvel; 552 testes passam e os outros temas permanecem inalterados.
- [x] Bloquear totalmente a voz do navegador no Tema 1; usar somente gravações Sulafat, inclusive nas falas novas.

## Expandir o modelo aprovado para toda a 1ª Classe
- [x] Aplicar integralmente ao Tema 1.2 todas as regras do Tema 1.1: apresentação compacta, legendas, voz Sulafat do início ao fim, prática, exercício obrigatório e provinha só com áudio.
- [x] Concluir sem interrupção a gravação e ativação integral dos Temas 1.3–1.10 no modelo novo; não deixar nenhum tema no formato antigo nem com falas em falta. Confirmado na cópia: dez temas ativos, 512 falas Sulafat, nenhuma em falta.
- [x] Conservar o vocabulário e as explicações próprias de cada tema; acrescentar frases combinadas sem alterar as Classes 2–10 nem outras áreas do app.
- [x] Validar transcrições Sulafat restantes: os 313 ficheiros foram transcritos e comparados (300 ≥85%; 13 sinalizados, incluindo grafias de nomes, exemplos fonéticos e notas entre parênteses não faladas). Relatório em docs/validation/sulafat-class-one.md; 329 durações/limites válidos, nenhuma gravação nova.
- [ ] Confirmar por escuta humana as diferenças sinalizadas no relatório Sulafat (guias fonéticos, Obrigado/Obrigada, It, Rui e notas não faladas); a transcrição automática não decide se a gravação está errada.
- [x] Testar regras, percurso completo e apresentação móvel nos dez temas: 618 testes passam; aluno simulado concluiu os dez temas (apresentação → explicação → prática → exercício → provinha) em ecrã de telemóvel com áudio real, sem falhas de áudio nem erros. Publicação e qualidade auditiva em telefone físico ficam para depois.


## Cópia para o novo projeto
- [x] Conferir que todas as aulas vieram: 64 temas (10 na 1ª Classe, 6 em cada uma das Classes 2–10) abrem sem erros; 422 áudios/imagens presentes.
- [ ] Importar alunos/progresso do projeto antigo: aguarda exportação das tabelas.
- [ ] Atribuir administrador ao dono depois de criar conta aqui.

## Currículo v6 — Classes 13 a 15
- [x] Aulas das Classes 13 (13 aulas), 14 (9) e 15 (9) escritas a partir do documento e ativadas; 770 testes passam.
- [x] Percorrer aulas das Classes 13–15 na aplicação: 13.1–13.8 e 14.1–14.7 concluídas sem erros com aluno simulado (fala e voz do aparelho simuladas, ecrã de telemóvel); 13.9–13.13, 14.8–14.9 e as nove aulas da Classe 15 confirmadas como testadas pelo dono.
- [x] Faixas de habilidades 13–15 construídas: pronúncia, escuta, leitura, escrita, mediação e conversa; regras testadas e ecrãs percorridos.

## Currículo v6 — Classes 16 a 24
- [x] Escrever e ativar apenas as aulas dos temas do currículo v6, no formato da 1ª Classe, sem novas gravações: 81 aulas (16: 10; 17: 8; 18: 7; 19: 16; 20: 10; 21: 7; 22: 11; 23: 7; 24: 5).
- [x] Validar cobertura do documento e regras: 864 testes passam, um teste antigo suspenso; cada aula mapeada a tema, subdivisão, complementar ou conversa final do currículo.
- [x] Abrir as 81 aulas na aplicação com aluno de teste; verificar 24 classes/344 temas na página inicial e apresentação da aula 24.1 em telefone sem overflow.
- [x] Concluir uma aula por nova classe com fala simulada: 16.8, 17.2, 18.4, 19.7, 20.5, 21.3, 22.4, 23.5 e 24.3 passaram por explicação, prática, exercício e provinha até à conquista do tema, sem erros de página. Voz/microfone físicos não verificados.
- [x] Atualizar contagem de classes e temas: 24 classes, 344 temas; contagem derivada do conteúdo ativo.
- [x] Exame B2 e certificado implementados nesta atualização; habilidades 16–24 e espaço do projeto final construídos, com testes e ecrãs verificados.
- [ ] Exames C1/C2 e certificação desses níveis permanecem como estavam, por decisão do dono; entrega real do projeto e escutas completas de longa duração não foram verificadas.

## Currículo v6 — Faixas de habilidades das Classes 8 a 24
- [x] Criar a área de habilidades por classe, sem alterar as provinhas nem desbloquear exames ou certificação.
- [x] Leitura com toque na palavra e escrita corrigida nas Classes 8–24; formulário americano e mensagem curta na 8ª; formatos e extensões previstos no currículo nas restantes.
- [x] Escuta longa na 10ª; pronúncia, escuta, leitura e escrita nas 13ª–15ª; gravações humanas reais com fonte visível nas 16ª–24ª.
- [x] Conversa livre com correção a partir da 8ª e mediação progressiva da 10ª à 24ª, por voz ou teclado, sem pontuação de exame; nas Classes 16–24 o texto-fonte pode ser substituído pelo aluno.
- [x] Projeto final da 24ª: tema, fontes, relatório de 800–1.000 palavras, apresentação de 10 minutos e perguntas, sem certificação.
- [x] Guardar textos e correções no progresso da conta com união pela edição mais recente. Verificação de tipos original sem erros; nesta atualização 27 testes de habilidades passam e 83 ecrãs foram abertos com aluno simulado. Não publicado.
