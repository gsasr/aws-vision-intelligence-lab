# AWS Vision & Intelligence Lab 🔎

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Mode](https://img.shields.io/badge/Execution-Local%20%2F%20Offline-success)](#modo-de-execucao-e-custos)
[![Tests](https://github.com/SEU-USUARIO/aws-vision-intelligence-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/SEU-USUARIO/aws-vision-intelligence-lab/actions/workflows/tests.yml)

Laboratório educacional para explorar fluxos de análise de imagens, documentos e áudio, relacionando implementações locais a serviços de inteligência artificial da AWS.

> **Transparência técnica:** esta versão é executada localmente e não chama Amazon Rekognition, Textract, Transcribe ou SageMaker. Os resultados são produzidos pelas bibliotecas locais indicadas em cada módulo. O projeto não apresenta heurísticas locais como se fossem resultados de IA da AWS.

## ✨ Funcionalidades

- **Imagens:** dimensões, formato, proporção, tamanho, brilho médio, cores predominantes, hash SHA-256 e metadados EXIF.
- **Documentos:** extração de texto de PDFs digitais com `pypdf`; OCR opcional de imagens com Tesseract instalado localmente.
- **Áudio:** transcrição opcional com `faster-whisper` em CPU local.
- **Relatórios:** exportação de resultados em JSON com data, modo de execução e método utilizado.
- **Interface:** aplicação web local com Streamlit.
- **Arquitetura:** mapeamento entre os casos de uso e serviços AWS para evolução futura.

## 🧱 Arquitetura

```mermaid
flowchart TD
    A[Usuário] --> B[Interface Streamlit]
    B --> C{Tipo de arquivo}
    C -->|Imagem| D[Pillow: metadados e estatísticas]
    C -->|PDF| E[pypdf: extração textual]
    C -->|Imagem com texto| F[Tesseract opcional]
    C -->|Áudio| G[faster-whisper opcional]
    D --> H[Resultado estruturado]
    E --> H
    F --> H
    G --> H
    H --> I[Relatório JSON]
```

## 🚀 Como executar

### 1. Pré-requisitos

- Python 3.10 ou superior.
- `pip` e ambiente virtual.

### 2. Instalação

```bash
git clone https://github.com/SEU-USUARIO/aws-vision-intelligence-lab.git
cd aws-vision-intelligence-lab
python -m venv .venv
```

Ative o ambiente virtual:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# Linux / macOS
source .venv/bin/activate
```

Instale as dependências e inicie:

```bash
pip install -r requirements.txt
streamlit run app.py
```

O Streamlit abrirá a aplicação no navegador, normalmente em `http://localhost:8501`.

### 3. Recursos opcionais

**OCR local de imagens:** instale `requirements-ocr.txt` e o executável Tesseract no sistema operacional. Para português, instale também o pacote de idioma `por` do Tesseract. Exemplo Windows: configure o Tesseract no PATH após a instalação.

```bash
pip install -r requirements-ocr.txt
```

**Transcrição local de áudio:**

```bash
pip install -r requirements-audio.txt
```

O `faster-whisper` pode baixar os pesos do modelo escolhido na primeira execução. O modelo `tiny` é o mais leve entre as opções apresentadas, mas ainda exige armazenamento, memória e processamento local.

## 🧪 Testes

```bash
pip install -r requirements-dev.txt
pytest -q
```

## 💸 Modo de execução e custos

- Não é necessário criar conta AWS.
- Não são solicitadas chaves ou credenciais AWS.
- Não há chamadas a APIs AWS nem provisionamento de recursos.
- O processamento básico ocorre na máquina local.
- O OCR e a transcrição opcionais podem exigir instalação/download de componentes e consumir recursos do computador e conexão de internet na configuração inicial.

Portanto, a aplicação não gera cobrança de serviços AWS na configuração entregue. Custos locais de energia, internet ou armazenamento não são estimados.

## ☁️ Relação com os serviços AWS

| Caso de uso | Serviço AWS relacionado | Implementação nesta versão |
|---|---|---|
| Identificar objetos, cenas e rótulos | Amazon Rekognition | Inspeção técnica de imagem com Pillow; não faz reconhecimento semântico |
| Extrair texto, tabelas e campos | Amazon Textract | pypdf para PDFs digitais; Tesseract opcional para OCR local |
| Converter fala em texto | Amazon Transcribe | faster-whisper opcional em CPU local |
| Criar experimentos de ML sem código | Amazon SageMaker Canvas | Fluxo conceitual e roteiro de estudo |

Consulte [`docs/aws-roadmap.md`](docs/aws-roadmap.md) para a evolução segura para serviços gerenciados.

## 📚 Aprendizados e insights

1. **Escolher a ferramenta pelo tipo de dado:** imagens, PDFs e áudio exigem pipelines distintos.
2. **Diferenciar extração de OCR:** PDFs digitais podem conter texto selecionável; documentos digitalizados precisam de reconhecimento óptico.
3. **Explicitar limites do método:** metadados e estatísticas de pixels não equivalem a reconhecer o conteúdo semântico de uma imagem.
4. **Separar interface e processamento:** módulos independentes facilitam testes, manutenção e futura substituição dos adaptadores locais por serviços cloud.
5. **Observar custos e responsabilidade:** serviços gerenciados podem cobrar por uso, armazenamento, requisições ou recursos provisionados. Uma arquitetura responsável precisa considerar retenção, região, permissões e desligamento dos recursos.
6. **Gerar evidências reproduzíveis:** relatórios JSON registram método, resultado e modo de execução.

## 🗺️ Próximas evoluções

- Adaptadores AWS isolados e explicitamente ativados pelo operador.
- Upload controlado para Amazon S3 com política de ciclo de vida.
- Amazon Rekognition para rótulos e moderação de imagens.
- Amazon Textract para formulários, tabelas e documentos digitalizados.
- Amazon Transcribe para transcrição gerenciada.
- SageMaker Canvas para experimentos tabulares e previsão.
- Autenticação, observabilidade, trilha de auditoria e testes de integração.

## 🖼️ Evidências da execução

Adicione capturas reais da aplicação à pasta `screenshots/` e insira-as aqui. Não foram incluídas imagens fictícias de execução.

```markdown
![Tela inicial](screenshots/home.png)
![Análise de imagem](screenshots/image-analysis.png)
![Extração de documento](screenshots/document-analysis.png)
```

## 📁 Estrutura do projeto

```text
aws-vision-intelligence-lab/
├── app.py
├── src/vision_lab/
│   ├── image_analysis.py
│   ├── document_analysis.py
│   ├── audio_analysis.py
│   └── reporting.py
├── tests/
├── docs/
├── samples/
├── screenshots/
├── requirements.txt
├── requirements-ocr.txt
├── requirements-audio.txt
└── README.md
```

## 📄 Licença

Distribuído sob a licença MIT. Consulte [`LICENSE`](LICENSE).

---

Desenvolvido como projeto prático de estudo de IA aplicada, Python e arquitetura em nuvem, inspirado na trilha **Análise Avançada de Imagens e Texto com IA na AWS** da DIO.
