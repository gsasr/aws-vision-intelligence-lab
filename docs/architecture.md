# Arquitetura da versão local

## Princípios

- Local-first: processar arquivos na máquina do usuário.
- Sem credenciais: nenhuma configuração AWS é necessária.
- Honestidade do método: distinguir metadados, extração textual, OCR e transcrição.
- Modularidade: interface Streamlit importa funções puras dos módulos `vision_lab`.
- Portabilidade: dependências opcionais isoladas em arquivos separados.

## Fluxo de dados

1. O usuário escolhe um tipo de análise e envia um arquivo.
2. A interface lê os bytes em memória e encaminha para o módulo correspondente.
3. O módulo valida formato/conteúdo e executa a análise local.
4. O resultado estruturado é apresentado e pode ser exportado como JSON.
5. O arquivo não é enviado a um backend ou serviço externo pela aplicação.

## Limitações conhecidas

- A inspeção de imagem não identifica semanticamente objetos ou pessoas.
- PDFs compostos apenas por imagens não terão texto extraído por `pypdf`; requerem OCR.
- OCR depende do Tesseract e dos pacotes de idioma instalados no sistema.
- Transcrição depende do `faster-whisper`, dos pesos do modelo e de recursos locais.
- Não há autenticação multiusuário nem armazenamento persistente de resultados.
