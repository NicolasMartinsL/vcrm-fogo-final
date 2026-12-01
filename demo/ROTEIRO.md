# Roteiro da gravação (sem áudio)

## Forma recomendada: uma execução só

1. Configure o Telegram uma vez com `configurar_telegram.cmd`.
2. Abra o web.telegram.org no Chrome, na conversa do bot. Não mostre o `.env`
   nem o token.
3. No OBS, use "Captura de Tela" e silencie os áudios. Inicie a gravação.
4. Dê dois cliques em `COMPLETO_gravar_com_telegram.cmd`.
5. Maximize a janela durante os slides. Na demonstração, deixe a janela e o
   Telegram lado a lado.
6. Na tela "Alertas no Telegram", mostre as mensagens no Chrome, volte à janela
   e aperte **Espaço**.
7. Ao terminar, pare a gravação.

Para treinar antes: `COMPLETO_ensaiar_sem_telegram.cmd`.
Teclas: **Q** encerra, **N** pula o trecho, **Espaço** continua após a pausa.

| Parte | Conteúdo | Duração aproximada |
|---|---|---|
| Abertura | Slides 1 a 6 e 10: título, motivação, projeto, dados, método, treino, aplicativo | 52 s |
| Demonstração | Fogo, fumaça, imagens do D-Fire, vídeo do isqueiro | 1 min |
| Pausa | Mostrar os alertas no Telegram | à sua escolha |
| Resultados | Slides 7, 8 e 9 e o slide de conclusões | 41 s |

O slide de conclusões (`slides/slide_11.png`) não faz parte da apresentação do
Gamma; foi criado para o vídeo.

---

# Instruções anteriores (partes separadas)


## Preparação (antes de gravar)

1. Abra o Chrome em **web.telegram.org**, entre na sua conta e abra a conversa
   que recebe os alertas. Feche ou recolha outras conversas que não devam
   aparecer no vídeo.
2. **Não abra o arquivo `.env` durante a gravação** (ele contém o token do bot).
3. Abra esta pasta (`demo`) no Explorador de Arquivos.
4. No OBS:
   - Fontes: **Captura de Tela** (monitor principal).
   - Mixer de áudio: silencie "Áudio do Desktop" e "Mic/Aux".
   - Configurações > Saída: formato de gravação **MP4** (ou MKV e depois
     Arquivo > Converter gravações).
5. Faça um ensaio com `ensaiar_sem_telegram.cmd` (não envia nada).
6. Ative o "Não perturbe" do Windows para não aparecerem notificações.

## Gravação

| Cena | O que mostrar | Tempo |
|---|---|---|
| 1 | `abertura.mp4` em tela cheia (título, motivação, projeto, aplicativo) | 25 s |
| 2 | Duplo clique em `demonstrar_com_telegram.cmd`. O comando com `--source` aparece no terminal: é só trocar esse valor para usar outra fonte | 10 s |
| 3 | Janela do vídeo com as caixas de fogo e fumaça, com o terminal ao lado mostrando "Telegram alert delivered" | 30 s |
| 4 | Chrome com o Telegram: a foto do alerta chegando. Espere um segundo alerta (30 s depois) para mostrar a chegada ao vivo | 35 s |
| 5 | Tecla **Q** na janela do vídeo; abrir a pasta `vcrm-final-main\Codigo\events` com as fotos salvas | 10 s |
| 6 | `resultados.mp4` em tela cheia (datasets, treino, teste cruzado, fumaça) | 34 s |

Dica: deixe o Telegram e a janela do vídeo lado a lado (tecla Windows + setas)
para aparecerem juntos quando o alerta chegar.

## Sequência única (recomendada)

Substitui as cenas 2 a 5 da tabela acima. Rode `sequencia_ensaiar_sem_telegram.cmd`
para treinar e `sequencia_demonstrar_com_telegram.cmd` para gravar
(cerca de 1 minuto; Q encerra, N pula o trecho).

| Trecho | Vídeo | Duração | Modelo |
|---|---|---|---|
| 1 | Fogo (`fire1.mp4`) | 10 s | D-Fire |
| 2 | Fumaça (armazém em Changsha) | 10 s | D-Fire |
| 3 | Imagens de teste do D-Fire | 20 s | D-Fire |
| 4 | Seu vídeo do isqueiro | 11 s | Indoor Fire Smoke |

Cada trecho é tratado como uma câmera diferente, então cada um pode gerar um
alerta (até 4 mensagens no Telegram). No ensaio houve um alerta por trecho.

Crédito do vídeo 2 (obrigatório): Huangdan2060, "Smoke from a warehouse fire in
Changsha, Hunan, China", CC BY 3.0, Wikimedia Commons.

O `fire1.mp4` já vem com uma caixa "Fire" desenhada no próprio vídeo; a do
sistema é a caixa com o rótulo em fundo colorido.

## Usar outro vídeo

Arraste o arquivo de vídeo para cima de `ensaiar_sem_telegram.cmd` ou de
`demonstrar_com_telegram.cmd`. Sem arrastar nada, é usado
`video_dataset_teste.mp4`.

## Como conectar uma câmera (para mostrar em texto, se quiser)

Rodando a partir de `vcrm-final-main\Codigo`:

| Fonte | Opção |
|---|---|
| Arquivo de vídeo | `--source caminho\do\video.mp4` |
| Câmera USB | `--source 0` |
| Câmera IP | `--source http://IP_DA_CAMERA:4747/video` ou `rtsp://...` |

As opções de câmera existem no aplicativo, mas **não foram testadas com uma
câmera real**.

## Sobre o vídeo do dataset

`video_dataset_teste.mp4` é uma sequência de 12 imagens do conjunto de teste do
D-Fire (2,5 s cada), sorteadas entre as que têm fogo ou fumaça, sem olhar o
resultado do modelo. O modelo não treinou com essas imagens, mas há imagens
parecidas no treino (ver limitações do relatório).

## Vídeo do isqueiro (gravado por você)

Atalhos `isqueiro_ensaiar_sem_telegram.cmd` e
`isqueiro_demonstrar_com_telegram.cmd`. Eles usam o modelo de **ambientes
internos** (`fire_smoke_indoor.pt`, treino C).

| Modelo (confiança mínima 0,4, antes dos filtros) | Quadros com detecção (de 342) |
|---|---|
| A (fire-wrpgm) | fogo 2, fumaça 25 |
| B (D-Fire) | fogo 0, fumaça 25 |
| C (Indoor) | fogo 83, fumaça 0 |

No modelo do D-Fire, a detecção de fumaça vista nas amostras é um falso positivo
sobre a parede. O modelo C detectou a chama do isqueiro em parte dos quadros. A chama azul do
maçarico apareceu marcada em pelo menos um quadro do ensaio, mas não na maioria
das amostras conferidas.

## Telegram

Antes de usar um atalho "com telegram", rode `configurar_telegram.cmd`.
