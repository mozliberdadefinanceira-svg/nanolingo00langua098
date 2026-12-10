# Sulafat — Classes 2 a 7

## Estado parcial

O dono autorizou a geração e validação do pacote, estimado em aproximadamente 14 créditos. O serviço interrompeu a geração por saldo esgotado depois de 20 dos 37 lotes. **Nenhum pacote incompleto foi ativado nas aulas.** A 1ª Classe, o currículo, os exames e as Classes 8–24 não foram alterados.

- Âmbito: 148 aulas (2: 16; 3: 24; 4: 21; 5: 20; 6: 28; 7: 39).
- Plano: 3.447 falas únicas, das quais 50 reutilizam Sulafat da 1ª Classe e 3.397 precisam de gravação nova.
- Voz utilizada: Sulafat, `google/gemini-3.8-flash-tts`; português brasileiro com exemplos ingleses, inglês americano em ritmo natural.
- Concluídos e guardados no CDN deste projeto: lotes 01–19 e 31, aproximadamente 100,8 minutos. Todos os 20 abriram e reproduziram no Chromium.
- Ainda não gerados: **20–30 e 32–37**, 17 lotes. Os pedidos 20 e 21 foram recusados por `credits_exhausted`; não há tarefas de geração pendentes.
- Limites das falas: medidos localmente com Whisper small e alinhamento global; diferenças ficam sinalizadas para revisão, nunca aprovadas silenciosamente.
- Integração e teste offline da aula: pendentes do pacote completo e da revisão das diferenças.
- Dezassete lotes têm medições guardadas; 113 falas precisam de revisão de transcrição/alinhamento, sobretudo nos lotes 08 e 15. Isto não confirma erros de gravação. Os lotes 17–19 estão gravados, mas ainda não medidos.
- Os 20 ficheiros também reproduziram offline por Blobs do cache; não foi testada uma aula com o novo pacote. Três testes do levantamento passaram.
- Os trabalhos concluídos registam 5,493 créditos de geração de áudio; o saldo total do workspace chegou a zero. Esse registo não atribui o restante consumo a esta tarefa.

## Retoma sem gravações duplicadas

1. Executar `bun scripts/export-classes-two-seven-sulafat-plan.ts` e `python3 scripts/prepare-classes-two-seven-audio.py`.
2. Restaurar as medições guardadas e descarregar os MP3 existentes pelos seus ponteiros em `src/assets/audio/sulafat-classes-2-7-NN.mp3.asset.json`, quando `/tmp` tiver sido apagado. Converter para WAV apenas para análise; nunca voltar a gerar os lotes 01–19 ou 31.
3. Gerar cada lote restante individualmente pelo CLI, com Sulafat e as mesmas instruções de entrega. O serviço permite **três gravações simultâneas**, não cinco. Não definir `maxOutputTokens=16384`: esse parâmetro foi recusado; as chamadas seguintes sem ele funcionaram.
4. Para uma chamada interrompida que devolva um identificador de trabalho, consultar esse trabalho antes de repetir a gravação. Dois pedidos iniciais falharam com `invalid_request`, sem resultado; nenhum MP3 aproveitável foi perdido.
5. Medir os lotes com `python3 scripts/align-classes-two-seven-audio.py NN ...`. `--reindex` reaproveita transcrições locais já existentes; não chama serviços pagos.
6. Rever as diferenças (sobretudo palavras isoladas, nomes de letras e grafias fonéticas). Um erro de transcrição não prova um erro da professora. O início de “Isto é um quarto” foi corrigido no alinhamento, sem regenerar o áudio.
7. Só depois de todos os lotes e limites estarem completos, executar `python3 scripts/package-classes-two-seven-audio.py`. O script recusa ficheiros ausentes, limites não resolvidos e substituição de catálogos existentes.
8. Integrar os catálogos por classe com carregamento separado e cache dos 37 MP3; conservar o âmbito da Sulafat, a 1ª Classe e a voz anterior fora das Classes 2–7. Testar cobertura, prática/provinha sem voz genérica e reprodução offline antes de concluir o roadmap.

As medições e o plano aprovados ficam junto deste relatório para permitir retoma depois de `/tmp` ser apagado. Nenhum ficheiro de áudio de aluno, senha ou sessão faz parte deste material.