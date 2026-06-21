import io
import os
import re
import zipfile
import tempfile
import streamlit as st
import fitz  # PyMuPDF

from converter import add_note_space


st.set_page_config(
    page_title="PDF Note Space Generator",
    page_icon="📝",
    layout="centered"
)


def format_file_size(size_in_bytes):
    """
    Dosya boyutunu okunabilir hale getirir.
    """
    if size_in_bytes < 1024:
        return f"{size_in_bytes} B"
    elif size_in_bytes < 1024 * 1024:
        return f"{size_in_bytes / 1024:.2f} KB"
    else:
        return f"{size_in_bytes / (1024 * 1024):.2f} MB"


def safe_filename(filename):
    """
    Dosya adını güvenli hale getirir.
    """
    name = os.path.splitext(filename)[0]
    name = re.sub(r"[^a-zA-Z0-9çğıöşüÇĞİÖŞÜ_-]", "_", name)
    name = name.strip("_")

    if not name:
        name = "pdf_file"

    return name


def render_first_page_preview(pdf_bytes, zoom=1.2):
    """
    PDF'in ilk sayfasını PNG olarak önizleme için üretir.
    """
    pdf_document = fitz.open(stream=pdf_bytes, filetype="pdf")

    try:
        if len(pdf_document) == 0:
            return None

        page = pdf_document[0]
        matrix = fitz.Matrix(zoom, zoom)
        pixmap = page.get_pixmap(matrix=matrix, alpha=False)

        return pixmap.tobytes("png")

    finally:
        pdf_document.close()


def reset_output():
    """
    Ayar veya dosya değişince eski indirme çıktısını temizler.
    """
    st.session_state.output_bytes = None
    st.session_state.output_filename = None
    st.session_state.output_mime = None
    st.session_state.output_size = None
    st.session_state.output_files_info = []
    st.session_state.first_output_preview = None


if "output_bytes" not in st.session_state:
    st.session_state.output_bytes = None

if "output_filename" not in st.session_state:
    st.session_state.output_filename = None

if "output_mime" not in st.session_state:
    st.session_state.output_mime = None

if "output_size" not in st.session_state:
    st.session_state.output_size = None

if "output_files_info" not in st.session_state:
    st.session_state.output_files_info = []

if "first_output_preview" not in st.session_state:
    st.session_state.first_output_preview = None


st.title("📝 PDF Note Space Generator")

st.write(
    "Ders notu PDF'lerinin yanına, üstüne veya altına not almak için boş alan ekler."
)


uploaded_files = st.file_uploader(
    "PDF dosyanı yükle",
    type=["pdf"],
    accept_multiple_files=True,
    on_change=reset_output
)


st.divider()


col1, col2 = st.columns(2)

with col1:
    side_label = st.selectbox(
        "Boş alan nereye eklensin?",
        [
            "Sağa",
            "Sola",
            "Üste",
            "Alta"
        ],
        on_change=reset_output
    )

with col2:
    ratio = st.number_input(
        "Boş alan oranı",
        min_value=0.25,
        max_value=5.0,
        value=1.0,
        step=0.25,
        on_change=reset_output
    )


paper_label = st.selectbox(
    "Boş alan tipi",
    [
        "Düz boş alan",
        "Çizgili",
        "Kareli",
        "Noktalı"
    ],
    on_change=reset_output
)


if paper_label == "Noktalı":
    spacing = st.slider(
        "Nokta aralığı",
        min_value=14,
        max_value=40,
        value=20,
        step=1,
        on_change=reset_output
    )
else:
    spacing = st.slider(
        "Çizgi / kare aralığı",
        min_value=8,
        max_value=40,
        value=20,
        step=1,
        on_change=reset_output
    )


pattern_color = st.color_picker(
    "Çizgi / nokta rengi",
    value="#BFBFBF",
    on_change=reset_output
)


side_map = {
    "Sağa": "right",
    "Sola": "left",
    "Üste": "top",
    "Alta": "bottom"
}


paper_map = {
    "Düz boş alan": "blank",
    "Çizgili": "lined",
    "Kareli": "grid",
    "Noktalı": "dots"
}


st.divider()


st.write("### Seçili Ayarlar")

st.write("**Boş alan yönü:**", side_label)
st.write("**Boş alan oranı:**", ratio)
st.write("**Boş alan tipi:**", paper_label)
st.write("**Çizgi / nokta aralığı:**", spacing)
st.write("**Çizgi / nokta rengi:**", pattern_color)


if uploaded_files:
    st.write("### Yüklenen Dosyalar")

    total_input_size = 0

    for uploaded_file in uploaded_files:
        file_size = len(uploaded_file.getbuffer())
        total_input_size += file_size
        st.write(f"- **{uploaded_file.name}** — {format_file_size(file_size)}")

    st.write("**Toplam giriş boyutu:**", format_file_size(total_input_size))


convert_button = st.button(
    "PDF'i dönüştür",
    type="primary",
    use_container_width=True
)


if convert_button:
    if not uploaded_files:
        st.error("Önce en az bir PDF dosyası yüklemelisin reis.")
    else:
        progress_bar = st.progress(0)
        status_text = st.empty()

        converted_files = []
        output_files_info = []

        try:
            with tempfile.TemporaryDirectory() as temp_dir:
                total_files = len(uploaded_files)

                for file_index, uploaded_file in enumerate(uploaded_files, start=1):
                    base_name = safe_filename(uploaded_file.name)

                    input_path = os.path.join(
                        temp_dir,
                        f"{file_index}_{base_name}.pdf"
                    )

                    output_filename = f"{base_name}_note_space.pdf"

                    output_path = os.path.join(
                        temp_dir,
                        output_filename
                    )

                    with open(input_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())

                    def update_progress(current_page, total_pages):
                        file_progress = current_page / total_pages

                        overall_progress = (
                            (file_index - 1) + file_progress
                        ) / total_files

                        progress_bar.progress(overall_progress)

                        status_text.write(
                            f"{file_index}/{total_files} dosya işleniyor: "
                            f"{uploaded_file.name} — "
                            f"{current_page}/{total_pages} sayfa"
                        )

                    add_note_space(
                        input_path=input_path,
                        output_path=output_path,
                        side=side_map[side_label],
                        ratio=float(ratio),
                        paper_type=paper_map[paper_label],
                        spacing=float(spacing),
                        pattern_color=pattern_color,
                        progress_callback=update_progress
                    )

                    with open(output_path, "rb") as f:
                        output_bytes = f.read()

                    converted_files.append(
                        {
                            "filename": output_filename,
                            "bytes": output_bytes
                        }
                    )

                    output_files_info.append(
                        {
                            "input_name": uploaded_file.name,
                            "output_name": output_filename,
                            "output_size": format_file_size(len(output_bytes))
                        }
                    )

            if converted_files:
                st.session_state.first_output_preview = render_first_page_preview(
                    converted_files[0]["bytes"]
                )

            if len(converted_files) == 1:
                st.session_state.output_bytes = converted_files[0]["bytes"]
                st.session_state.output_filename = converted_files[0]["filename"]
                st.session_state.output_mime = "application/pdf"
                st.session_state.output_size = format_file_size(
                    len(converted_files[0]["bytes"])
                )

            else:
                zip_buffer = io.BytesIO()

                with zipfile.ZipFile(
                    zip_buffer,
                    mode="w",
                    compression=zipfile.ZIP_DEFLATED
                ) as zip_file:
                    for converted_file in converted_files:
                        zip_file.writestr(
                            converted_file["filename"],
                            converted_file["bytes"]
                        )

                zip_bytes = zip_buffer.getvalue()

                st.session_state.output_bytes = zip_bytes
                st.session_state.output_filename = "converted_pdfs_note_space.zip"
                st.session_state.output_mime = "application/zip"
                st.session_state.output_size = format_file_size(len(zip_bytes))

            st.session_state.output_files_info = output_files_info

            progress_bar.progress(1.0)
            status_text.write("İşlem tamamlandı.")

            st.success("PDF dosyaları başarıyla oluşturuldu.")

        except Exception as e:
            st.session_state.output_bytes = None
            st.session_state.output_filename = None
            st.session_state.output_mime = None
            st.session_state.output_size = None
            st.session_state.output_files_info = []
            st.session_state.first_output_preview = None

            progress_bar.empty()
            status_text.empty()

            st.error("PDF dönüştürülürken hata oluştu.")
            st.exception(e)


if st.session_state.output_bytes is not None:
    st.divider()

    st.write("### Çıktı Hazır")

    st.write("**Çıkış dosyası:**", st.session_state.output_filename)

    if st.session_state.output_size is not None:
        st.write("**Çıktı boyutu:**", st.session_state.output_size)

    if st.session_state.output_files_info:
        st.write("### Oluşturulan Dosyalar")

        for info in st.session_state.output_files_info:
            st.write(
                f"- **{info['output_name']}** — {info['output_size']}"
            )

    if st.session_state.first_output_preview is not None:
        st.write("### Çıktı PDF Önizleme")

        st.image(
            st.session_state.first_output_preview,
            caption="Dönüştürülmüş PDF - 1. sayfa",
            use_container_width=True
        )

    st.download_button(
        label="📥 Çıktıyı indir",
        data=st.session_state.output_bytes,
        file_name=st.session_state.output_filename,
        mime=st.session_state.output_mime,
        use_container_width=True
    )