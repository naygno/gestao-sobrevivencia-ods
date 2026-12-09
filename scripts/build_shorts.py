import shutil
import subprocess
import sys
from pathlib import Path

import fitz  # PyMuPDF
import imageio_ffmpeg

# Configurações de voz neural (mesmo motor do pipeline Colab)
VOICE = "pt-BR-AntonioNeural"
VOICE_RATE = "+5%"

# Caminhos relativos à raiz do repositório
ROOT_DIR = Path(__file__).resolve().parent.parent
PDF_PATH = ROOT_DIR / "dist" / "guia_sobrevivencia_ods.pdf"
FRAMES_DIR = ROOT_DIR / "assets" / "frames"
SHORTS_DIR = ROOT_DIR / "dist" / "shorts"

# Mapeamento 1:1 entre páginas do PDF (índice base 0) e roteiros das pílulas
SHORTS_SPEC = [
    {
        "page_index": 1,  # Página 2: A Regra dos 2 Caixas
        "slug": "short_01_dois_caixas",
        "script": (
            "Você já trabalhou o dia inteiro, vendeu bem, e no fim do mês olhou pro bolso "
            "e sentiu que o dinheiro sumiu? Isso acontece quando você mistura o dinheiro da casa "
            "com o dinheiro do trabalho. Paga a gasolina, compra a mistura do almoço e repõe "
            "mercadoria tudo do mesmo bolo. A solução é simples: crie dois caixas. "
            "O Caixa Um é o dinheiro sagrado do trabalho. Dele só sai dinheiro pra comprar "
            "a próxima carga, sacola, gasolina ou material. Pode ser uma conta Pix separada "
            "ou uma bolsinha só pra isso. Já o Caixa Dois é o seu salário de casa. "
            "Só depois de garantir o estoque de amanhã é que você tira a sua parte pras contas "
            "da família. Nunca tire do Caixa Um sem anotar pra repor."
        ),
    },
    {
        "page_index": 2,  # Página 3: Os Gastos Invisíveis
        "slug": "short_02_custos_invisiveis",
        "script": (
            "Quando todo mundo no bairro cobra o mesmo preço pela unha, pela fruta ou pela diária, "
            "não dá pra simplesmente subir o valor e perder cliente. Então, como fazer sobrar "
            "mais dinheiro no fim do mês? Cortando os ralos invisíveis. "
            "Se você atende em casa, a estufa, o motorzinho ou o freezer puxam energia mesmo "
            "dividindo o mesmo padrão da residência. A dica é juntar as clientes em horários "
            "seguidos pra não esquentar a estufa à toa, e já separar de dois a quatro reais por dia "
            "pra ajudar na conta de luz. Na rua, tire o valor do gelo, das sacolas, da garrafinha "
            "e do combustível antes de contar o seu lucro. Parecem trocados pequenos, "
            "mas no fim do mês eles comem boa parte do seu ganho."
        ),
    },
    {
        "page_index": 3,  # Página 4: Chega de Jogar Dinheiro Fora
        "slug": "short_03_desperdicio_zero",
        "script": (
            "Cada fruta amassada, esmalte seco ou massa endurecida é dinheiro seu indo pro lixo. "
            "Veja três cuidados rápidos que salvam o seu bolso hoje. Primeiro, pra quem vende fruta "
            "na rua: nunca empilhe abacaxis ou melancias direto na carroceria sem proteção. "
            "Forre com papelão duplo ou espuma e deixe espaço entre a lona e a fruta pro ar circular "
            "no sol da tarde. E deixe sempre os mais maduros na frente pra girar primeiro. "
            "Segundo, na beleza: compre cores menos pedidas em vidrinhos menores, limpe a rosca "
            "antes de fechar e use frasco dosador pra acetona não derramar. "
            "Terceiro, na obra: bata massa e cimento por etapa do turno pra não perder material "
            "endurecido às cinco da tarde. Cuidar do material é ganhar sem precisar trabalhar mais."
        ),
    },
    {
        "page_index": 4,  # Página 5: Reserva pra Não Parar
        "slug": "short_04_reserva_ferramentas",
        "script": (
            "Se a sua ferramenta quebrar hoje, como você trabalha amanhã? Um pneu furado, "
            "um motorzinho queimado, um alicate cego ou uma colher de pedreiro gasta acontecem "
            "sem avisar. Quando não tem reserva, o conserto engole o dinheiro da próxima carga "
            "ou da feira de casa. Pra evitar esse susto, comece hoje a Caixinha da Ferramenta. "
            "Em todo dia trabalhado, separe apenas de dois a cinco reais em moedas ou num Pix separado. "
            "Parece pouco, mas em um mês você junta até cento e vinte reais sem sentir peso no orçamento. "
            "Esse dinheiro protege o seu ganha-pão pra trocar peça, arrumar pneu ou repor perda "
            "sem quebrar o caixa do trabalho."
        ),
    },
]


def get_ffmpeg_binary() -> str:
    return shutil.which("ffmpeg") or imageio_ffmpeg.get_ffmpeg_exe()


def sanitize_rate(rate: str) -> str:
    clean = rate.strip()
    return clean if clean.startswith(("+", "-")) else f"+{clean}"


def export_pdf_frames() -> None:
    if not PDF_PATH.exists():
        raise FileNotFoundError(
            f"PDF não encontrado em {PDF_PATH}. Compile src/latex/main.tex primeiro."
        )

    FRAMES_DIR.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(PDF_PATH)

    if len(doc) < 5:
        raise ValueError(
            f"O PDF possui {len(doc)} páginas; são necessárias exatamente 5 páginas (Capa + 4 Módulos)."
        )

    # Exporta capa (página 1) + módulos (páginas 2 a 5) em 1080px de largura (9:16)
    for idx in range(5):
        page = doc[idx]
        zoom = 1080.0 / page.rect.width
        pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
        out_name = "frame_00_capa.png" if idx == 0 else f"{SHORTS_SPEC[idx - 1]['slug']}.png"
        out_path = FRAMES_DIR / out_name
        pix.save(out_path)
        print(f"[FRAME] Gerado: {out_path.name} ({pix.width}x{pix.height})")


def generate_audio(script_text: str, mp3_path: Path) -> None:
    temp_txt = mp3_path.with_suffix(".tmp.txt")
    temp_txt.write_text(script_text, encoding="utf-8")
    try:
        cmd = [
            sys.executable,
            "-m",
            "edge_tts",
            "--voice",
            VOICE,
            "--rate",
            sanitize_rate(VOICE_RATE),
            "-f",
            str(temp_txt),
            "--write-media",
            str(mp3_path),
        ]
        subprocess.run(cmd, check=True)
        print(f"[AUDIO] Gerado: {mp3_path.name}")
    finally:
        if temp_txt.exists():
            temp_txt.unlink()


def mux_short_video(ffmpeg_bin: str, png_path: Path, mp3_path: Path, mp4_path: Path) -> None:
    # Força 1080x1920 par (evita erro yuv420p) e baixa taxa de bits para WhatsApp/Shorts
    vf_filter = (
        "scale=1080:1920:force_original_aspect_ratio=decrease,"
        "pad=1080:1920:(ow-iw)/2:(oh-ih)/2,"
        "format=yuv420p"
    )
    cmd = [
        ffmpeg_bin,
        "-y",
        "-loop",
        "1",
        "-framerate",
        "2",
        "-i",
        str(png_path),
        "-i",
        str(mp3_path),
        "-c:v",
        "libx264",
        "-tune",
        "stillimage",
        "-crf",
        "28",
        "-preset",
        "medium",
        "-vf",
        vf_filter,
        "-r",
        "24",
        "-c:a",
        "aac",
        "-b:a",
        "128k",
        "-shortest",
        "-movflags",
        "+faststart",
        str(mp4_path),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    size_mb = mp4_path.stat().st_size / (1024 * 1024)
    print(f"[VIDEO] Gerado: {mp4_path.name} ({size_mb:.2f} MB)")


def main() -> None:
    SHORTS_DIR.mkdir(parents=True, exist_ok=True)
    ffmpeg_bin = get_ffmpeg_binary()
    print(f"Usando FFmpeg: {ffmpeg_bin}")

    export_pdf_frames()

    for spec in SHORTS_SPEC:
        slug = spec["slug"]
        png_path = FRAMES_DIR / f"{slug}.png"
        mp3_path = SHORTS_DIR / f"{slug}.mp3"
        mp4_path = SHORTS_DIR / f"{slug}.mp4"

        generate_audio(spec["script"], mp3_path)
        mux_short_video(ffmpeg_bin, png_path, mp3_path, mp4_path)

    print("\nPipeline concluído. Arquivos MP4 e MP3 prontos em dist/shorts/.")


if __name__ == "__main__":
    main()