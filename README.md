# MP4 Transcript

Aplicativo Python para transcrever vídeos `.mp4` usando `openai-whisper` em ambiente Docker.

## Como funciona

- Lê arquivos `.mp4` da pasta `input/`.
- Converte o áudio para `.mp3` na pasta `output/`.
- Gera a transcrição em arquivo `.md` na pasta `output/`.
- Gera também legendas em formato `.vtt` (WebVTT) na pasta `output/`.

## Pré-requisitos

- Docker instalado
- Docker Compose habilitado (`docker compose`)

## Estrutura esperada

- Coloque os vídeos em `input/`
- Consulte os resultados em `output/`

## Execução com Docker Compose (recomendado)

No diretório raiz do projeto, execute:

```bash
docker compose up --build
```

Esse comando:

- constrói a imagem usando `Dockerfile/python_app.Dockerfile`
- instala dependências Python e `ffmpeg`
- executa `python main.py`

### Executar novamente sem rebuild

```bash
docker compose up
```

### Executar em segundo plano

```bash
docker compose up -d --build
```

### Parar o serviço

```bash
docker compose down
```

## Execução com Docker (sem Compose)

### 1) Build da imagem

```bash
docker build -t mp4-transcript -f Dockerfile/python_app.Dockerfile .
```

### 2) Run do container

```bash
docker run --rm -v ${PWD}:/app mp4-transcript
```

No PowerShell (Windows), se `${PWD}` não funcionar no seu ambiente:

```powershell
docker run --rm -v ${PWD.Path}:/app mp4-transcript
```

## Observações

- O processamento considera apenas arquivos com extensão `.mp4` em `input/`.
- O modelo Whisper carregado atualmente é `small`.
- O projeto cria automaticamente as pastas `input/` e `output/` caso não existam.
- Cada vídeo processado gera dois arquivos de transcrição: `.md` e `.vtt`.
