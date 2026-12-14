from __future__ import annotations
import json
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from vision_lab.image_analysis import analyze_image
from vision_lab.document_analysis import extract_document_text
from vision_lab.audio_analysis import transcribe_audio
from vision_lab.reporting import build_report

st.set_page_config(page_title="AWS Vision & Intelligence Lab", page_icon="🔎", layout="wide")
st.markdown("""
<style>
.block-container {padding-top: 2rem; padding-bottom: 3rem; max-width: 1180px;}
.hero {padding: 1.7rem 1.8rem; border-radius: 18px; background: linear-gradient(120deg,#101b35,#1b4770); color: white; margin-bottom: 1.2rem;}
.hero h1 {font-size:2.25rem; margin:0 0 .35rem 0; color:white;}
.hero p {font-size:1.05rem; opacity:.9; margin:0;}
.metric-note {font-size:.85rem; color: #64748b;}
</style>
<div class="hero"><h1>🔎 AWS Vision &amp; Intelligence Lab</h1><p>Laboratório local de análise de imagens, documentos e áudio — com foco em aprendizado de serviços AWS.</p></div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("Laboratório")
    page = st.radio("Navegação", ["Visão geral", "Analisar imagem", "Ler documento", "Transcrever áudio", "Arquitetura AWS"])
    st.divider()
    st.success("Modo local ativo")
    st.caption("Sem credenciais AWS, sem chamadas à nuvem e sem cobrança de serviços AWS nesta aplicação.")

if page == "Visão geral":
    st.subheader("Explore os recursos")
    st.write("Este laboratório demonstra fluxos de análise multimídia executados localmente. Ele não finge executar Rekognition, Textract ou Transcribe: cada resultado informa o método realmente utilizado.")
    cols = st.columns(3)
    for col, title, desc, tag in [
        (cols[0], "🖼️ Imagens", "Dimensões, formato, cores predominantes, brilho e metadados EXIF.", "Pillow"),
        (cols[1], "📄 Documentos", "Extração de texto de PDFs e OCR opcional de imagens.", "pypdf / Tesseract"),
        (cols[2], "🎙️ Áudio", "Transcrição opcional usando modelo Whisper executado na máquina.", "faster-whisper"),
    ]:
        with col:
            st.markdown(f"### {title}")
            st.write(desc)
            st.caption(f"Tecnologia: {tag}")
    st.info("Para comparar com a nuvem, consulte a documentação em docs/aws-roadmap.md. Nenhuma integração AWS é ativada nesta versão de custo zero.")
    st.markdown("#### Fluxo de execução")
    st.code("Arquivo local → validação → processamento local → resultado estruturado → relatório JSON", language="text")

elif page == "Analisar imagem":
    st.subheader("Análise de imagem")
    upload = st.file_uploader("Envie uma imagem", type=["png", "jpg", "jpeg", "webp", "bmp", "tiff"])
    if upload:
        data = upload.getvalue()
        try:
            result = analyze_image(data)
            left, right = st.columns([1, 1.2])
            with left:
                st.image(data, caption=upload.name, use_container_width=True)
            with right:
                st.metric("Resolução", f"{result['width']} × {result['height']}")
                m1, m2 = st.columns(2)
                m1.metric("Megapixels", result["megapixels"])
                m2.metric("Tamanho", f"{result['file_size_bytes'] / 1024:.1f} KB")
                st.write("**Cores predominantes**")
                for color in result["dominant_colors"]:
                    st.markdown(f"<span style='display:inline-block;width:18px;height:18px;border-radius:4px;background:{color['hex']};vertical-align:middle'></span> `{color['hex']}`", unsafe_allow_html=True)
            with st.expander("Ver metadados completos"):
                st.json(result)
            st.download_button("Baixar relatório JSON", build_report("image_inspection", result), file_name="image-analysis-report.json", mime="application/json")
            st.caption(result["analysis_type"])
        except ValueError as exc:
            st.error(str(exc))

elif page == "Ler documento":
    st.subheader("Extração de texto de documentos")
    upload = st.file_uploader("Envie um PDF ou imagem", type=["pdf", "png", "jpg", "jpeg", "tif", "tiff", "bmp"])
    if upload:
        try:
            result = extract_document_text(upload.getvalue(), upload.name)
            a, b = st.columns(2)
            a.metric("Caracteres extraídos", result["characters"])
            b.metric("Páginas", result["pages"])
            st.caption(result["method"])
            if result.get("ocr_needed"):
                st.warning("Nenhum texto foi extraído. Se o PDF for digitalizado ou a imagem contiver texto, configure o OCR local conforme README.md.")
            st.text_area("Texto extraído", result["text"], height=280)
            st.download_button("Baixar relatório JSON", build_report("document_text_extraction", result), file_name="document-analysis-report.json", mime="application/json")
        except ValueError as exc:
            st.error(str(exc))

elif page == "Transcrever áudio":
    st.subheader("Transcrição local de áudio")
    st.warning("A transcrição usa um modelo local opcional. O primeiro uso pode baixar pesos do modelo Whisper para a sua máquina; isso não é uma chamada AWS.")
    upload = st.file_uploader("Envie um áudio", type=["wav", "mp3", "m4a", "mp4", "mpeg", "mpga", "webm", "ogg", "flac"])
    model = st.selectbox("Modelo", ["tiny", "base", "small"], index=0, help="Modelos maiores tendem a consumir mais memória e tempo.")
    if upload and st.button("Iniciar transcrição"):
        with st.spinner("Processando localmente. A primeira execução pode demorar..."):
            try:
                result = transcribe_audio(upload.getvalue(), upload.name, model_size=model)
                st.metric("Duração", f"{result['duration_seconds']} s")
                st.caption(f"Idioma detectado: {result['language']} · {result['model']}")
                st.text_area("Transcrição", result["text"], height=260)
                st.download_button("Baixar relatório JSON", build_report("audio_transcription", result), file_name="audio-transcription-report.json", mime="application/json")
            except (RuntimeError, ValueError) as exc:
                st.error(str(exc))

elif page == "Arquitetura AWS":
    st.subheader("Mapeamento conceitual para serviços AWS")
    st.write("A versão atual é deliberadamente offline. A tabela relaciona a necessidade de negócio ao serviço AWS que poderia atendê-la em uma evolução futura.")
    st.table([
        {"Necessidade": "Detecção de objetos, cenas e rótulos", "Serviço AWS": "Amazon Rekognition", "Implementação atual": "Inspeção de metadados e estatísticas de pixels"},
        {"Necessidade": "OCR e extração de campos", "Serviço AWS": "Amazon Textract", "Implementação atual": "pypdf; Tesseract opcional para imagens"},
        {"Necessidade": "Transcrição de fala", "Serviço AWS": "Amazon Transcribe", "Implementação atual": "faster-whisper opcional, local"},
        {"Necessidade": "Experimentos de ML sem código", "Serviço AWS": "Amazon SageMaker Canvas", "Implementação atual": "Roteiro conceitual documentado"},
    ])
    st.info("Não há boto3, chamadas API AWS, buckets S3, endpoints, jobs ou recursos provisionados nesta versão. Consulte docs/aws-roadmap.md antes de implementar integrações reais.")

st.divider()
st.caption("AWS Vision & Intelligence Lab · Execução local · Projeto educacional independente · v1.0.0")
