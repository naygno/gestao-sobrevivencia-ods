# Gestão de Sobrevivência e Desperdício Zero (ODS 8 e 12)

### Artefato Central: Kit Híbrido de Sobriedade Financeira e Operacional para Autônomos

[![ODS 8](https://img.shields.io/badge/ODS-8%20Trabalho%20Decente%20e%20Crescimento%20Econ%C3%B4mico-A21942)](https://brasil.un.org/pt-br/sdgs/8)
[![ODS 12](https://img.shields.io/badge/ODS-12%20Consumo%20e%20Produ%C3%A7%C3%A3o%20Respons%C3%A1veis-BF8B2E)](https://brasil.un.org/pt-br/sdgs/12)
[![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-green)](LICENSE)
[![Telemetria Integrada](https://img.shields.io/github/actions/workflow/status/naygno/gestao-sobrevivencia-ods/telemetry.yml?label=Telemetria%20Short.io%20%2B%20YouTube&style=flat-square&color=2ea043)](https://github.com/naygno/gestao-sobrevivencia-ods/actions)

<p align="center">
  <a href="https://github.com/naygno/gestao-sobrevivencia-ods/releases/latest">
    <img src="https://img.shields.io/badge/%E2%AC%87%20DOWNLOAD%20DO%20PDF-vers%C3%A3o%20mais%20recente-blue?style=for-the-badge" alt="Download do Guia">
  </a>
</p>

<p align="center">
  <img src="assets/banner_projeto.png" alt="Gestão de Sobrevivência e Desperdício Zero - Economia Informal" width="100%">
</p>

## 📌 Sobre o Projeto

O **Gestão de Sobrevivência ODS** é um projeto de extensão universitária desenvolvido na graduação em Ciência da Computação (UFBRA — Atividade Extensionista III). A iniciativa aplica princípios de *Lean ICT* (Tecnologia Enxuta) e design de baixo atrito cognitivo para capacitar trabalhadores autônomos e informais da região sul de Palmas/TO (estética domiciliar, vendas ambulantes de alimentos e construção civil).

A solução substitui apostilas textuais densas por um **Kit Híbrido de Sobrevivência** entregue via WhatsApp: pílulas audiovisuais curtas (até 1 minuto, geradas por síntese de voz neural sobre telas estáticas 9:16) combinadas a uma micro-cartilha visual leve em PDF, focadas na separação prática de contas (ODS 8) e no corte de desperdícios operacionais (ODS 12).

---

## 📺 Demonstração Prática (IHC)

A investigação empírica em campo revelou forte rejeição a textos contábeis complexos e preferência explícita por áudios e vídeos curtos. Para eliminar saltos cognitivos, cada módulo da micro-cartilha 9:16 foi convertido em uma pílula audiovisual vertical (Shorts), com locução sintetizada via Python (`edge-tts`) e compartilhamento direto via WhatsApp.

[![Assista aos Microvídeos](https://img.shields.io/badge/YouTube-Playlist_Pilulas_9_16-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://short.io/PENDENTE_YOUTUBE_PLAYLIST)

*Os vídeos utilizam os frames exportados diretamente do código-fonte LaTeX (`src/latex/main.tex`) combinados a áudio neural (`pt-BR-AntonioNeural` / `pt-BR-FranciscaNeural`) via FFmpeg.*

---

## 🔬 Fundamentação Epistêmica e Problema de Campo

A arquitetura da intervenção fundamenta-se na convergência entre indicadores macroeconômicos e os dados qualitativos coletados em campo:

1. **A Dimensão da Informalidade e a Confusão Patrimonial (ODS 8):**
   Segundo a PNAD Contínua do IBGE (nov/2025–jan/2026), a taxa de informalidade no Brasil atingiu **37,5% da população ocupada** (cerca de **38,5 milhões de trabalhadores**). Levantamento do Sebrae com mais de 6,1 mil microempreendedores aponta que cerca de **60% misturam as finanças do negócio com as contas pessoais**, comprometendo o fluxo de giro. Em campo, confirmou-se que a precificação segue tabelamentos informais por setor geográfico ou repasse empírico do custo bruto, ocultando o lucro líquido real.
2. **Perdas Pós-Colheita, Insumos e Custos Invisíveis (ODS 12):**
   De acordo com dados da Embrapa e da FAO, entre **40% e 50% das frutas e hortaliças** se perdem entre a colheita e o consumo no Brasil, concentrando **50% das perdas na etapa de manuseio e transporte**. Nas entrevistas locais, evidenciaram-se perdas mecânicas de frutas transportadas sob lona, descarte de esmaltes por baixo giro e desconhecimento do consumo elétrico de equipamentos compartilhados em padrão residencial único.
3. **Barreira Cognitiva em Educação Financeira (IHC):**
   A coleta empírica demonstrou evasão imediata diante de questionamentos técnicos (*"só perguntas difíceis"*) e demanda explícita por conteúdos sonoros curtos. A atomização do conteúdo em pílulas de até 1 minuto reduz a carga cognitiva e viabiliza a absorção técnica em rotinas exaustivas de trabalho na rua e em domicílio.

---

### 📊 Telemetria de Impacto e Engajamento

O monitoramento segue uma arquitetura bimodal que trata os cliques e visualizações estritamente como **amostra (*proxy metric*)** de alcance no funil de conversão, evitando confundir acesso digital com adoção comportamental integral (validada à parte por sondagem qualitativa no WhatsApp).

#### 1. Funil de Intenção Direta (Short.io API)

Métricas rastreadas via links encurtados distribuídos diretamente no WhatsApp:

<!-- TELEMETRY_START -->
* 📄 **Acessos à Micro-Cartilha Visual (PDF 9:16):** **0** cliques (`PENDENTE_SHORT_PDF`).
* 🎬 **Acessos às Pílulas Audiovisuais (YouTube):** **0** cliques (`PENDENTE_SHORT_VIDEO`).
* 🕒 **Última sincronização:** *(Aguardando primeiro disparo de campanha)*
<!-- TELEMETRY_END -->

#### 2. Alcance e Retenção Audiovisual (YouTube Data API v3 & Studio)

| Identificador | Artefato Audiovisual | Duração | Visualizações | Retenção Média | Função no Funil |
| :---: | :--- | :---: | :---: | :---: | :--- |
| `PENDENTE` | **Pílula 1: Regra dos 2 Caixas (Casa × Trabalho)** | ~0m 50s | **0** | — | Separação financeira (ODS 8) |
| `PENDENTE` | **Pílula 2: Custos Invisíveis no Preço Fixo** | ~0m 50s | **0** | — | Energia, combustível e sacolas (ODS 8/12) |
| `PENDENTE` | **Pílula 3: Corte de Perdas (Frutas e Insumos)** | ~0m 55s | **0** | — | Transporte e giro de estoque (ODS 12) |
| `PENDENTE` | **Pílula 4: Reserva de Ferramentas e Giro** | ~0m 45s | **0** | — | Sustentabilidade operacional (ODS 8/12) |
| **TOTAL** | **Suíte Audiovisual Completa (4 Shorts)** | — | **0** | — | **Alcance Global do Ecossistema** |

> **Nota de Engenharia de Dados (Consistência Eventual):** Pode haver defasagem temporária entre o contador público obtido via *YouTube Data API v3* e os dados internos do *YouTube Studio* em razão de arquitetura de consistência eventual e cache de borda.

---

## 📈 Histórico de Conversão e Impacto

Os dados acima são atualizados automaticamente via pipeline de CI/CD (**GitHub Actions + Python + Short.io API + YouTube Data API v3**), preservando o anonimato absoluto dos participantes por meio da coleta estrita de métricas agregadas.

<p align="center">
  <img src="assets/telemetry_chart.png" alt="Painel Bimodal de Telemetria (Short.io vs YouTube)" width="100%">
</p>

---

## 🚀 Artefatos do Projeto

1. **Micro-Cartilha de Sobrevivência e Desperdício Zero (PDF 9:16):**
   * Disponível via [GitHub Releases](https://github.com/naygno/gestao-sobrevivencia-ods/releases/latest) e em `dist/guia_sobrevivencia_ods.pdf`.
   * Diagramada em LaTeX nativo (`108mm × 192mm`, Tema Nord, pacote `microtype`) para leitura confortável em smartphones populares.
2. **Suíte de Pílulas Audiovisuais (Shorts 9:16):**
   * Geradas via `scripts/build_shorts.py` combinando os cards exportados do PDF com locução neural (`edge-tts`).

---

## 📁 Estrutura de Diretórios

```text
gestao-sobrevivencia-ods/
├── .github/
│   └── workflows/
│       └── telemetry.yml
├── assets/
│   ├── banner_projeto.png
│   ├── capa_guia_9_16.png
│   ├── frames/
│   └── telemetry_chart.png
├── dist/
│   ├── guia_sobrevivencia_ods.pdf
│   └── shorts/
├── scripts/
│   ├── build_shorts.py
│   └── fetch_telemetry.py
├── src/
│   └── latex/
│       └── main.tex
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🛠️ Tecnologias e Ferramentas

* **Engenharia de Dados e Automação:** Python 3.11, Pandas, Matplotlib, Requests, GitHub Actions, Short.io API, YouTube Data API v3.
* **Design e Tipografia:** LaTeX (`pdflatex`, Tema Nord, `tcolorbox`, `microtype`, `fontawesome5`), Inkscape (SVG / Flat Design).
* **Síntese Audiovisual:** Python `edge-tts` (vozes neurais pt-BR), Poppler (`pdftoppm`), FFmpeg.

---

## 💻 Compilação Local do Documento

Para compilar a micro-cartilha a partir do código-fonte TeX (requer TeX Live ou MiKTeX instalado):

```bash
cd src/latex
pdflatex -interaction=nonstopmode main.tex
```

---

## 📚 Referências

* **EMBRAPA / FAO.** *Perdas e desperdício de alimentos no Brasil: manuseio, transporte e cadeia pós-colheita de frutas e hortaliças.* Embrapa Agroindústria de Alimentos / Estratégia Intersetorial PDA.
* **IBGE.** *Pesquisa Nacional por Amostra de Domicílios Contínua (PNAD Contínua): Indicadores de Informalidade no Mercado de Trabalho.* Rio de Janeiro: IBGE, 2026.
* **ONU.** *Objetivos de Desenvolvimento Sustentável (ODS 8 e ODS 12).* Agenda 2030 para o Desenvolvimento Sustentável.
* **SEBRAE.** *Pesquisa Hábitos de Uso de Produtos Financeiros por Microempreendedores Individuais (MEI).* Brasília: Sebrae, 2023.