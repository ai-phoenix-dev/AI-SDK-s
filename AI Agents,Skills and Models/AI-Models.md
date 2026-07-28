# AI Models

| | |
|---|---|
| **Organisation** | AI Phoenix Ltd |
| **Author** | Warrick |
| **Last updated** | 3 June 2026 |
| **Status** | Active |

> A reference guide to the core families of AI model architectures — what they are, how they work, real-world examples, and the platforms and connectors that expose them.

---

## Table of Contents

1. [Transformer-Based Models](#1-transformer-based-models)
2. [Frontier LLM Benchmark Landscape (Mid-2026)](#2-frontier-llm-benchmark-landscape-mid-2026)
3. [Diffusion Models](#3-diffusion-models)
4. [Generative Adversarial Networks (GANs)](#4-generative-adversarial-networks-gans)
5. [Variational Autoencoders (VAEs)](#5-variational-autoencoders-vaes)
6. [Traditional Machine Learning Models](#6-traditional-machine-learning-models)
7. [Quick-Reference Comparison Table](#7-quick-reference-comparison-table)

---

## 1. Transformer-Based Models

### What it is

Transformers are the dominant architecture in modern AI. Introduced in the 2017 paper *"Attention is All You Need"*, they process input as sequences of tokens and use a mechanism called **self-attention** to understand relationships between all tokens simultaneously — rather than reading left-to-right like older models. This makes them extremely powerful for language, code, images, audio, and more.

Most "large language models" (LLMs) and modern multimodal models are transformer-based.

### How it works (simplified)

1. Input is broken into tokens (words, sub-words, pixels, audio frames).
2. Each token is embedded as a vector.
3. The **attention mechanism** lets every token look at every other token and decide what's relevant.
4. Layers of this process build up understanding of context, meaning, and structure.
5. The model predicts the most likely next token (or outputs a full response).

### Real-world examples

| Model | Creator | Type |
|---|---|---|
| **ChatGPT / GPT-4o** | OpenAI | Text, vision, audio |
| **Claude 3.x / 4.x** | Anthropic | Text, vision, documents |
| **Gemini 1.5 / 2.0** | Google DeepMind | Text, vision, audio, video |
| **Grok 3** | xAI | Text, vision |
| **LLaMA 3** | Meta | Open-source text |
| **Mistral / Mixtral** | Mistral AI | Open-source text |
| **BERT / T5** | Google | Classification, search, summarisation |
| **Whisper** | OpenAI | Speech-to-text (audio transformer) |
| **CLIP** | OpenAI | Image-text understanding |

### Platforms & connectors

| Platform | What it provides |
|---|---|
| **Anthropic API** | Claude family — direct API or via SDK |
| **OpenAI API** | GPT-4o, GPT-4 Turbo, DALL-E 3 |
| **Google AI Studio / Vertex AI** | Gemini models, PaLM, embedding models |
| **Azure OpenAI Service** | GPT-4o, GPT-4 hosted in Azure |
| **AWS Bedrock** | Claude, Titan, Mistral, LLaMA via AWS |
| **Hugging Face Inference API** | Thousands of open-source transformer models |
| **Groq** | Ultra-fast inference for LLaMA, Mixtral |
| **Together AI** | Open-source model hosting |
| **Replicate** | Run any open-source model via API |
| **Snowflake Cortex AI** | LLM inference (Complete, Embed, Classify) inside Snowflake — Mistral, LLaMA, Arctic |
| **xAI API** | Grok models — text and vision via api.x.ai |
| **LangChain / LlamaIndex** | Orchestration frameworks that wrap any LLM |

### Code Examples

| File | Description |
|---|---|
| [`Code Examples/Transformers/image_captioning_blip.py`](./Code%20Examples/Transformers/image_captioning_blip.py) | Image captioning using BLIP (Salesforce) via Hugging Face Transformers |

---

## 2. Frontier LLM Benchmark Landscape (Mid-2026)

> **Source:** Perplexity research report, mid-2026. Specific benchmark figures are reproduced as reported and have not been independently verified by AI Phoenix — treat as directionally accurate rather than authoritative. Two internal inconsistencies in the source data are flagged inline below.
>
> **Note on model naming:** The source refers to Anthropic's top model as "Claude Opus 4.5/4.6". Anthropic's current naming convention places the flagship at `claude-opus-4-8`; the 4.5/4.6 designators may refer to earlier 4.x releases or a Perplexity mis-identification.

As of mid-2026, the top six frontier labs sit within **79 Arena Elo points** of each other. Competitive differentiation has shifted toward cost, reliability, and domain-specific performance rather than raw benchmark scores.

### 2.1 Arena Elo Rankings (March 2026)

| Rank | Company | Top Model | Arena Elo |
|---|---|---|---|
| 1 | **Anthropic** | Claude Opus 4.x | 1,503 |
| 2 | **xAI** | Grok 4 / 4.1 | 1,495 ¹ |
| 3 | **Google** | Gemini 3.5 Pro / 3 Pro | 1,494 ¹ |
| 4 | **OpenAI** | GPT-5.5 / GPT-5.4 | 1,481 |
| 5 | **Alibaba** | Qwen3.7 Max | 1,449 |
| 6 | **DeepSeek** | R2 / V4 Pro | 1,424 |

¹ *Minor discrepancy in source data: Grok's Elo is given as both 1,495 and 1,483 in different sections of the report; Gemini's as both 1,494 and 1,501. Figures above use the primary summary table values.*

---

### 2.2 Model-by-Model Highlights

#### Anthropic — Claude Opus 4.x

| Benchmark | Score |
|---|---|
| Arena Elo | 1,503 |
| SWE-bench Verified (coding) | 80.9% — record high |
| GPQA Diamond (expert knowledge) | 74.9% |
| ARC-AGI-2 (novel reasoning) | 37.6% — ~2× GPT-5.1 |
| MMMU (multimodal understanding) | 87.0% |

**Key strengths:** Coding, safety, long-context reasoning.

---

#### Google — Gemini 3.5 Pro / 3 Pro

| Benchmark | Score |
|---|---|
| Arena Elo | 1,494 (1,501 reported Dec 2025) |
| GPQA Diamond | **92.6% — field leader** |
| HLE with search | ~43% |
| IMO 2025 (maths olympiad) | 35 pts — gold medal level |
| Context window | 1M tokens |

**Key strengths:** Multimodal (video, audio, images), mathematical reasoning, long-context.

---

#### xAI — Grok 4 / Grok 4.1

| Benchmark | Score |
|---|---|
| Arena Elo | 1,495 (1,483 in source highlights) |
| SWE-bench (coding) | 75% |
| GPQA | 91.3% |

**Key strengths:** Coding, real-time data via X/Twitter integration, vision.

---

#### OpenAI — GPT-5.5 / GPT-5.4

| Benchmark | Score |
|---|---|
| Arena Elo | 1,481 |
| GPQA | **92.8%** |
| SWE-bench | 74.9% |
| GDPval (accuracy) | Field leader |

**Key strengths:** Generalist all-rounder, largest ecosystem (6 of top 7 most-used models), best real-world accuracy (GDPval).

---

#### DeepSeek — R2 / V4 Pro

| Benchmark | Score |
|---|---|
| Arena Elo | 1,424 |
| IMO 2025 (maths) | Gold-level score |

**Key strengths:** Undisputed open-weights leader. Competitive with GPT-5 and Gemini 3 at a fraction of the cost. Strong multilingual logic and reasoning.

---

#### Meta — Llama 4 Maverick / 3.1 405B

| Benchmark | Score |
|---|---|
| Llama 3.1 405B score | 41 (benchmark composite) |
| Llama 4 Scout context | 10M tokens |

**Key strengths:** First natively multimodal open-weight family. Open-source, self-hostable, rivalling proprietary models on many tasks.

---

#### Alibaba — Qwen3.7 Max

| Benchmark | Score |
|---|---|
| Arena Elo | 1,449 |
| Intelligence Index | 56.6 (99th percentile) |
| GPQA | 92.3% |
| SWE-Pro (agentic coding) | 60.6% |
| Context window | 1M tokens |

**Key strengths:** Agentic AI, cost-effectiveness (60% cheaper, 8× better workload management), long context.

---

### 2.3 Key Takeaways

- **Coding leader:** Anthropic (SWE-bench 80.9%)
- **Expert knowledge leader:** OpenAI GPQA 92.8%, Gemini 92.6%, Alibaba 92.3% — all within 0.5 points
- **Maths leader:** Gemini (IMO 2025 gold), DeepSeek (IMO gold-level)
- **Open-weights leader:** DeepSeek R2 / Meta Llama 4
- **Cost/performance leader:** Alibaba Qwen3.7, DeepSeek
- **Ecosystem leader:** OpenAI (most widely deployed models)

---

## 3. Diffusion Models

### What it is

Diffusion models are generative models that learn to **reverse a noise process**. During training, the model is shown data (e.g. an image) with increasing amounts of random noise added, step by step, until it is pure noise. The model learns to undo each step. At inference time, you start from pure noise and the model progressively denoises it into a coherent output — an image, video, or audio clip.

Diffusion models have become the gold standard for **image and video generation** because they produce high-quality, diverse, and controllable outputs.

### How it works (simplified)

1. **Forward process (training):** Gradually add Gaussian noise to an image over many steps.
2. **Reverse process (generation):** A neural network (typically a U-Net or transformer) learns to predict and remove noise at each step.
3. At inference, start with random noise and run the reverse process ~20–50 steps to produce an image.
4. **Conditioning:** Text prompts, images, or other signals guide the denoising toward a desired output.

### Real-world examples

| Model | Creator | Output type |
|---|---|---|
| **Stable Diffusion 3** | Stability AI | Images |
| **DALL-E 3** | OpenAI | Images |
| **Midjourney v6** | Midjourney | Images |
| **Imagen 3** | Google DeepMind | Images |
| **Adobe Firefly** | Adobe | Images, vectors |
| **Sora** | OpenAI | Video |
| **Runway Gen-3** | Runway ML | Video |
| **Udio / Suno** | Udio / Suno AI | Music/audio |
| **AudioLDM** | Various | Audio |

### Platforms & connectors

| Platform | What it provides |
|---|---|
| **Stability AI API** | Stable Diffusion via REST API |
| **OpenAI Images API** | DALL-E 3 image generation |
| **Replicate** | Stable Diffusion, ControlNet, LoRA models |
| **Leonardo AI** | Fine-tuned diffusion models, image editor |
| **Adobe Firefly API** | Enterprise-safe image generation |
| **Midjourney** | Via Discord bot or (beta) direct API |
| **Fal.ai** | Fast diffusion model inference |
| **ComfyUI / Automatic1111** | Local self-hosted Stable Diffusion GUIs |
| **Azure AI Content Safety + DALL-E** | Managed, safe image generation in Azure |
| **Hugging Face Diffusers** | Python library for diffusion models |

---

## 4. Generative Adversarial Networks (GANs)

### What it is

GANs, introduced by Ian Goodfellow in 2014, consist of **two neural networks in competition**:

- The **Generator** creates synthetic data (images, audio, etc.) from random noise.
- The **Discriminator** tries to tell real data apart from the generator's fakes.

They train together in an adversarial loop — the generator gets better at fooling the discriminator, and the discriminator gets better at spotting fakes. The result is a generator that can produce highly realistic outputs.

GANs were the dominant image generation architecture before diffusion models largely superseded them for most tasks. They remain relevant for **real-time generation**, **style transfer**, and **data augmentation**.

### How it works (simplified)

1. Generator takes a random noise vector (latent code) and outputs a synthetic sample (e.g. a face).
2. Discriminator receives both real samples and generated samples and outputs a probability: real or fake.
3. Generator is trained to maximise the discriminator's error (fool it more).
4. Discriminator is trained to minimise its error (catch fakes better).
5. Equilibrium: generator produces outputs indistinguishable from real data.

### Real-world examples

| Model | Creator | Use case |
|---|---|---|
| **StyleGAN 3** | NVIDIA | Photorealistic face/object generation |
| **CycleGAN** | UC Berkeley | Image-to-image translation (e.g. horse → zebra) |
| **BigGAN** | DeepMind | High-resolution, class-conditional image synthesis |
| **Pix2Pix** | UC Berkeley | Conditional image translation (sketch → photo) |
| **GauGAN / Canvas** | NVIDIA | Semantic layout → photorealistic landscape |
| **DeepFaceLab** | Various | Face-swap / deepfake (research/detection context) |
| **Artbreeder** | Various | GAN-based image blending and morphing |

### Platforms & connectors

| Platform | What it provides |
|---|---|
| **NVIDIA Canvas** | GauGAN-based painting-to-landscape tool |
| **Artbreeder** | Web-based GAN image blending |
| **Hugging Face (model hub)** | StyleGAN, CycleGAN, BigGAN model checkpoints |
| **Replicate** | Run GAN models via API |
| **Runway ML** | Includes GAN-based tools alongside diffusion |
| **TensorFlow / PyTorch** | Frameworks for training/running custom GANs |
| **NVIDIA StyleGAN3 (GitHub)** | Official open-source release |
| **Roboflow** | GAN-based synthetic data generation for CV datasets |

---

## 5. Variational Autoencoders (VAEs)

### What it is

A VAE is a type of generative model that learns a **compressed, structured representation (latent space)** of data. It has two parts:

- The **Encoder** compresses input data into a latent vector (a smaller set of numbers that captures the essential features).
- The **Decoder** reconstructs data from that latent vector.

The "variational" part means the latent space is probabilistic — the encoder outputs a distribution (mean + variance) rather than a single point. This forces the latent space to be continuous and smooth, so you can sample from it or interpolate between points to generate new, valid outputs.

VAEs are particularly used in **anomaly detection**, **drug discovery**, **data compression**, and as components inside larger systems (e.g. Stable Diffusion uses a VAE to encode/decode images into and out of its latent space).

### How it works (simplified)

1. Encoder maps input → distribution in latent space (mean μ, variance σ).
2. A sample z is drawn from that distribution.
3. Decoder reconstructs the input from z.
4. Loss = reconstruction error + KL divergence (penalty for the latent distribution deviating from a standard normal).
5. At generation time, sample z directly from the standard normal and run the decoder.

### Real-world examples

| Model / Use case | Domain |
|---|---|
| **Stable Diffusion's VAE** | Encodes images to/from latent space for diffusion |
| **β-VAE** | Disentangled representation learning (research) |
| **MolVAE / JTVAE** | Molecular generation in drug discovery |
| **VQ-VAE (Vector Quantised)** | Used in DALL-E 1 and audio codecs |
| **Anomaly detection in manufacturing** | Detects defective products by spotting out-of-distribution latent codes |
| **Face interpolation** | Smoothly morphing between two faces in latent space |

### Platforms & connectors

| Platform | What it provides |
|---|---|
| **Hugging Face Diffusers** | VAE components used within diffusion pipelines |
| **Stability AI (SD VAE)** | Stable Diffusion's VAE is separately downloadable |
| **Google Vertex AI** | AutoML and custom model training (VAEs via custom containers) |
| **AWS SageMaker** | Train and host custom VAE models |
| **PyTorch / Keras** | Primary frameworks for implementing VAEs from scratch |
| **DeepChem** | Drug-discovery VAEs for molecular property prediction |
| **Weights & Biases** | Experiment tracking for VAE training runs |

---

## 6. Traditional Machine Learning Models

### What it is

"Traditional" or "classical" ML refers to the family of algorithms that predate deep learning — models built on statistical principles and hand-crafted features rather than end-to-end learned representations. Despite being older, they remain highly effective for **structured/tabular data**, **classification**, **regression**, **clustering**, and scenarios where data is limited or interpretability is critical.

These models are often faster, cheaper, and more explainable than deep learning alternatives for the right problems.

### Sub-types

| Category | Algorithms |
|---|---|
| **Supervised — Classification** | Logistic Regression, Decision Trees, Random Forest, Gradient Boosting (XGBoost, LightGBM, CatBoost), SVM, k-NN |
| **Supervised — Regression** | Linear Regression, Ridge/Lasso, Gradient Boosting Regressors |
| **Unsupervised — Clustering** | k-Means, DBSCAN, Hierarchical Clustering, Gaussian Mixture Models |
| **Unsupervised — Dimensionality Reduction** | PCA, t-SNE, UMAP |
| **Anomaly Detection** | Isolation Forest, One-Class SVM, LOF |
| **Time Series** | ARIMA, Prophet, Exponential Smoothing |

### Real-world examples

| Model | Common use case |
|---|---|
| **XGBoost / LightGBM** | Fraud detection, credit scoring, Kaggle competitions |
| **Random Forest** | Medical diagnosis, feature importance analysis |
| **k-Means** | Customer segmentation, image compression |
| **ARIMA / Prophet** | Sales forecasting, demand planning |
| **Logistic Regression** | Email spam detection, binary classification |
| **SVM** | Text classification, image recognition (small datasets) |
| **Isolation Forest** | Network intrusion detection, manufacturing quality control |

### Platforms & connectors

| Platform | What it provides |
|---|---|
| **scikit-learn** | The standard Python ML library — all classical algorithms |
| **XGBoost / LightGBM / CatBoost** | Dedicated gradient boosting libraries |
| **AWS SageMaker** | Managed ML training, AutoML, built-in algorithms |
| **Google Vertex AI AutoML** | No-code/low-code ML on tabular, text, image data |
| **Azure Machine Learning** | End-to-end ML platform with AutoML |
| **H2O.ai** | AutoML with strong support for gradient boosting |
| **DataRobot** | Enterprise AutoML and model deployment |
| **Weights & Biases** | Experiment tracking and model registry |
| **MLflow** | Open-source ML lifecycle management |
| **Snowflake Cortex ML** | ML functions (Forecast, Anomaly Detection, Classify) directly on Snowflake data — no data movement |
| **Databricks** | Spark-based ML at scale (MLlib + scikit-learn) |

---

## 7. Quick-Reference Comparison Table

| Architecture | Best for | Output type | Speed | Cost to run | Interpretability |
|---|---|---|---|---|---|
| **Transformer** | Language, code, reasoning, multimodal | Text, images, audio | Medium | Medium–High | Low |
| **Diffusion** | High-quality image/video/audio generation | Images, video, audio | Slow (many steps) | High | Low |
| **GAN** | Real-time generation, style transfer, data augmentation | Images, video | Fast (single forward pass) | Medium | Low |
| **VAE** | Latent-space exploration, anomaly detection, compression | Images, molecules, embeddings | Fast | Low–Medium | Medium |
| **Traditional ML** | Tabular/structured data, classification, regression, forecasting | Predictions, clusters, labels | Very fast | Very low | High |

---

*This guide is part of the AI Phoenix **AI Agents, Skills and Models** knowledge base.*
