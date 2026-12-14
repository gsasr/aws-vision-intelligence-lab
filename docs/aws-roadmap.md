# Roadmap de integração AWS (não ativado)

Este documento descreve uma evolução possível. Nada aqui cria recursos, executa jobs ou chama APIs AWS.

## Mapeamento dos componentes

| Componente local | Serviço gerenciado possível | Observação |
|---|---|---|
| Inspeção de imagem | Amazon Rekognition | `DetectLabels`, `DetectText` e outros recursos têm cobrança e limites próprios. |
| Extração de texto PDF/imagem | Amazon Textract | Avaliar `DetectDocumentText` ou `AnalyzeDocument` conforme o documento. |
| Transcrição de áudio | Amazon Transcribe | Considerar idioma, formato, tamanho, armazenamento e política de retenção. |
| Experimentos tabulares | Amazon SageMaker Canvas | É uma experiência gerenciada; verificar custos de workspace, sessões e recursos associados. |
| Armazenamento temporário | Amazon S3 | Usar bucket privado, criptografia, política de ciclo de vida e acesso mínimo. |

## Controles obrigatórios antes de implementar

1. Criar orçamento e alertas de faturamento na conta AWS.
2. Definir região e confirmar disponibilidade/preços dos serviços.
3. Usar IAM com privilégio mínimo; nunca colocar access keys no repositório.
4. Preferir credenciais temporárias e perfis/roles apropriados.
5. Definir retenção e exclusão de documentos e áudios; avaliar LGPD.
6. Implementar limites de tamanho, tipo de arquivo, timeout e tratamento de erros.
7. Criar testes com dados sintéticos e não sensíveis.
8. Medir custos por operação e oferecer mecanismo explícito de desligamento.
9. Implementar integrações por adaptadores, mantendo o modo local como padrão.

## Exemplo de arquitetura futura

```mermaid
flowchart LR
    U[Usuário autenticado] --> API[API / aplicação]
    API --> S3[(S3 privado)]
    API --> R[Rekognition]
    API --> T[Textract]
    API --> A[Transcribe]
    R --> O[Orquestração e normalização]
    T --> O
    A --> O
    O --> DB[(Persistência mínima)]
    O --> UI[Relatório]
```

## Fora do escopo da versão sem custos

- Provisionamento de buckets, roles, endpoints ou workspaces.
- Chamadas a serviços AWS.
- Execução de jobs de treinamento ou inferência gerenciada.
- Promessa de que qualquer uso futuro da AWS será gratuito.
