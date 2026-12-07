# Free Tier Finder data

Verified free tiers, promos and startup credits for AI and developer tools. This is the source data for [freetierfinder.com](https://freetierfinder.com).

![Last checked](https://img.shields.io/badge/last%20checked-2026--12--06-blue) ![Tools](https://img.shields.io/badge/tools-431-informational) ![Promos](https://img.shields.io/badge/promos-133-informational) ![License: CC BY 4.0](https://img.shields.io/badge/data%20license-CC%20BY%204.0-lightgrey)

- Site: https://freetierfinder.com
- Machine-readable summary: https://freetierfinder.com/llms.txt

## Files

| File | Contents |
| --- | --- |
| `data/tools.json`, `data/tools.csv` | 431 tools with active free tiers |
| `data/promos.json`, `data/promos.csv` | 133 promos, credits and startup programs |
| `data/dropped.json` | Entries removed after their free tier ended or could not be confirmed |
| `scripts/export.py` | Regenerates the data files, this README and the changelog |

### Fields

| Field | Meaning |
| --- | --- |
| `name` | Tool or offer name |
| `category` | Tool category, or offer type for promos |
| `what_you_get` | What the free tier or offer includes |
| `how_to_get_it` | How to claim it |
| `requirements` | Eligibility or account requirements |
| `catch` | Main limitation |
| `no_card_status` | Whether a payment card is required, as stated by the vendor |
| `official_source_url` | Vendor page the facts were taken from |
| `date_checked` | Date the facts were last checked (YYYY-MM-DD) |
| `page_url` | Entry page on freetierfinder.com |

## Methodology

- Every entry is verified on the vendor's official pricing, documentation or announcement page. Third-party sources are not used.
- Each entry records the source URL and the date it was checked.
- Where the vendor does not state a fact (for example, whether a card is required), the field says so instead of guessing.
- Entries are removed when the free tier or offer is no longer active. Removed entries are listed in `data/dropped.json`.
- Source URLs are official vendor URLs only. No affiliate or referral links are included.

## Tools by category

### AI Agents

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Aider](https://freetierfinder.com/tool/aider) | Terminal coding agent that maps your codebase, auto-commits to git, and works with cloud or local LLMs. | Not stated on pricing page | 2026-12-06 |
| [Botpress](https://freetierfinder.com/tool/botpress) | 3 AI agents, 3 seats, 100 conversations, Help Center, community support. | Not stated on pricing page | 2026-12-06 |
| [Cline](https://freetierfinder.com/tool/cline) | The open-source Cline VS Code extension and CLI, MCP Marketplace, community support. | Not stated on pricing page | 2026-12-06 |
| [CrewAI](https://freetierfinder.com/tool/crewai) | Studio visual editor and AI copilot, GitHub integration, templates, export as MCP server, 50 workflow executions a month. | Not stated on pricing page | 2026-12-06 |
| [Dify](https://freetierfinder.com/tool/dify) | 200 message credits to try models from OpenAI, Anthropic, Gemini, xAI and Tongyi, then switch to your own API key; 5 apps. | Not stated on pricing page | 2026-12-06 |
| [Genspark](https://freetierfinder.com/tool/genspark) | 100 credits a day for Genspark's AI agents, 1 GB of AI Drive storage and Speakly voice input (4,000 words a week). | Not stated on pricing page | 2026-12-06 |
| [Grok Build (formerly Cursor)](https://freetierfinder.com/tool/cursor) | Grok Build (the app formerly called Cursor) with limited agent requests on the Free plan, plus limited Grok Chat requests. | Not stated on pricing page | 2026-12-06 |
| [Hark](https://freetierfinder.com/tool/hark) | All Hark Pro features, no ads; the free usage amount is not published. | Not stated on pricing page | 2026-12-06 |
| [Kilo Code](https://freetierfinder.com/tool/kilo-code) | Open-source agentic coding assistant and code completion; works with any AI model. | Not stated on pricing page | 2026-12-06 |
| [Landbot](https://freetierfinder.com/tool/landbot) | Build a website or WhatsApp chatbot with the full no-code builder and templates: 100 chats a month, 1 seat, and a WhatsApp test number. | No (stated on pricing page) | 2026-12-06 |
| [Langflow](https://freetierfinder.com/tool/langflow) | Drag-and-drop agent and flow builder with Python under the hood; deploy flows as APIs. | Not stated on pricing page | 2026-12-06 |
| [Letta](https://freetierfinder.com/tool/letta) | Stateful AI agents that keep long-term memory (from the MemGPT team), in the web app and CLI: 3 agents, bring your own model keys or ChatGPT/Codex, Kimi or Z.AI coding plans. | Not stated on pricing page | 2026-12-06 |
| [LiveKit Cloud](https://freetierfinder.com/tool/livekit-cloud) | Agent deployment, observability, simulations, a global edge network, 1,000 agent session minutes a month, 5 concurrent agent sessions, $2.50 in inference credits and 1 free phone number. | No (stated on pricing page) | 2026-12-06 |
| [Manus](https://freetierfinder.com/tool/manus) | 300 refreshing credits a day, with 1 concurrent task and 2 scheduled automations. | Not stated on pricing page | 2026-12-06 |
| [OpenHands](https://freetierfinder.com/tool/openhands) | Agent Canvas, the open-source (MIT) OpenHands agent: it runs on your laptop or a shared VM, works with any agent (Codex, Claude, etc.) and includes automations. | Not stated on pricing page | 2026-12-06 |
| [RegieGO](https://freetierfinder.com/tool/regiego) | 1,000 one-time credits per person for account research, contact enrichment, message drafting and agents, with a free built-in CRM, sending from your own Gmail or Outlook. | No (stated on pricing page) | 2026-12-06 |
| [Rival.io](https://freetierfinder.com/tool/rival-io) | A $0 Personal Workspace with unlimited DeepSeek 4 Flash (one concurrent connection) and a $1 one-time run balance. | No (stated on pricing page) | 2026-12-06 |
| [Roomote](https://freetierfinder.com/tool/roomote) | The same Roomote app as Cloud, self-hosted, all features, no license needed under 10 users. | Not stated on pricing page | 2026-12-06 |
| [Viktor](https://freetierfinder.com/tool/viktor) | Up to $100 in free credits for Viktor, an AI coworker that works inside Slack and Microsoft Teams across 9,800+ tools. | No (stated on pricing page) | 2026-12-06 |
| [Zep](https://freetierfinder.com/tool/zep) | Long-term memory for AI agents: a temporal context graph built from chats and business data, with retrieval APIs and an MCP server: 10,000 credits a month. | Not stated on pricing page | 2026-12-06 |

### AI APIs

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Cloudflare Workers AI](https://freetierfinder.com/tool/cloudflare-workers-ai) | 10,000 Neurons per day at no charge. | Not stated on pricing page | 2026-12-06 |
| [Cohere](https://freetierfinder.com/tool/cohere) | Free API calls with a Trial API key. | Not stated on pricing page | 2026-12-06 |
| [Google AI Studio](https://freetierfinder.com/tool/google-ai-studio) | Free input and output tokens for some Gemini models plus Google AI Studio access. | Not stated on pricing page | 2026-12-06 |
| [Groq](https://freetierfinder.com/tool/groq) | Free API plan with per-model rate limits (for example 30 requests a minute and 1,000 a day on gpt-oss-120b). | Not stated on pricing page | 2026-12-06 |
| [Hugging Face](https://freetierfinder.com/tool/hugging-face) | Hub hosting for models, datasets and Spaces, with Spaces on free CPU Basic (2 vCPU, 16 GB) and ZeroGPU hardware: 5 minutes of ZeroGPU time a day on a free account, and up to 2 hosted ZeroGPU Spaces. | Not stated on pricing page | 2026-11-08 |
| [llama.cpp](https://freetierfinder.com/tool/llama-cpp) | Run open-weight GGUF models locally on CPU or GPU, with a CLI and an OpenAI-compatible HTTP server (llama-server). | Not stated on pricing page | 2026-12-06 |
| [LlamaParse](https://freetierfinder.com/tool/llamaparse) | LlamaIndex's LlamaParse platform for turning PDFs, Office files and images into clean text, tables and JSON for AI apps and RAG, with 10K free credits on the $0 Pay-as-you-go plan. | Not stated on pricing page | 2026-12-06 |
| [LM Studio](https://freetierfinder.com/tool/lm-studio) | Run local LLMs with llama.cpp and MLX, the Bionic agent, offline voice transcription, LM Link for up to 5 devices and limited web search. | Not stated on pricing page | 2026-12-06 |
| [Mem0](https://freetierfinder.com/tool/mem0) | A memory layer for AI agents and chatbots with unlimited end users: 50,000 memory writes and 10,000 retrievals a month with your own LLM key (10,000 and 1,000 in the first 30 days, with model calls on Mem0). | Not stated on pricing page | 2026-12-06 |
| [Mistral Studio](https://freetierfinder.com/tool/mistral-studio) | Access to Mistral Studio on Mistral's Free plan (alongside limited Vibe chat). API usage amounts on Free are not published on the pricing page. | Not stated on pricing page | 2026-12-06 |
| [NVIDIA NIM](https://freetierfinder.com/tool/nvidia-nim) | Free NIM API endpoints for prototyping, plus self-hosting NIM on up to 16 GPUs for development. | Not stated on pricing page | 2026-12-06 |
| [Ollama](https://freetierfinder.com/tool/ollama) | Run models locally on your own hardware with no subscription; local use is always unlimited. | Not stated on pricing page | 2026-12-06 |
| [OpenRouter](https://freetierfinder.com/tool/openrouter) | 25+ free models from 4 free providers via chat and API, with activity logs. | Not stated on pricing page | 2026-12-06 |
| [OVHcloud AI Endpoints](https://freetierfinder.com/tool/ovhcloud-ai-endpoints) | Anonymous calls to OVHcloud's hosted open models: 2 requests per minute, per IP and per model, with no account or API key. | No (anonymous access needs no account or key) | 2026-12-06 |
| [Sarashina](https://freetierfinder.com/tool/sarashina) | Free API access to Sarashina3 mini, nano, embedding, rerank, guard and translate, plus browser chat and Japanese-English translation. | Not stated on pricing page | 2026-12-06 |
| [TwelveLabs](https://freetierfinder.com/tool/twelvelabs) | $0 plan with 3 GB of media storage, transcription, thumbnails and search, and a monthly allowance for Analyze, Segment and Embed on video. | Not stated on pricing page | 2026-12-06 |
| [Voyage AI](https://freetierfinder.com/tool/voyage-ai) | The first 200 million tokens free on voyage-4-large, voyage-4, voyage-4-lite, voyage-context-4 and voyage-code-4 embeddings and on rerank-3 and rerank-3-lite, plus 200M text tokens and 150B pixels on the multimodal models. | Not stated on pricing page | 2026-12-06 |

### AI Audio

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [AIVA](https://freetierfinder.com/tool/aiva) | AI-composed music with 3 MP3 or MIDI downloads a month and tracks up to 3 minutes, for non-commercial use. | No | 2026-12-06 |
| [AssemblyAI](https://freetierfinder.com/tool/assemblyai) | Up to 185 hours of pre-recorded transcription and up to 333 hours of streaming transcription on the free tier. | No (stated on pricing page) | 2026-12-06 |
| [Cartesia](https://freetierfinder.com/tool/cartesia) | 20K credits a month for text to speech and speech to text (about 27 minutes of Sonic-3.6 audio), plus $1 a month of prepaid voice-agent usage. | Not stated on pricing page | 2026-12-06 |
| [Deepgram](https://freetierfinder.com/tool/deepgram) | Speech-to-text (Nova-3, Flux), text-to-speech (Aura) and voice agent APIs with a $200 credit, about 26,000 minutes of Nova-3 streaming transcription. | No (stated on pricing page) | 2026-12-06 |
| [ElevenLabs](https://freetierfinder.com/tool/elevenlabs) | 10,000 credits a month for text to speech, speech to text, sound effects and more; 3 Studio projects. | Not stated on pricing page | 2026-12-06 |
| [Gladia](https://freetierfinder.com/tool/gladia) | 50€ in free API credits for new accounts (about 312 hours of async Solaria-3 transcription, or 73 hours real-time), with 100+ languages and speaker diarization on Starter. | Not stated on pricing page | 2026-12-06 |
| [Mubert](https://freetierfinder.com/tool/mubert) | AI music generation with 25 MusicGen tracks a month, limited Chat2Music use and 5 MP3 downloads a month for non-commercial projects. | Not stated on pricing page | 2026-12-06 |
| [Murf AI](https://freetierfinder.com/tool/murf-ai) | 10 minutes of voice generation and 10 projects in the Murf Studio editor, with Business plan features to try (no downloads). | No (stated on pricing page) | 2026-12-06 |
| [Onepin](https://freetierfinder.com/tool/onepin) | 1,000 one-time credits, about 15 minutes of validated audio. | No (stated on pricing page) | 2026-12-06 |
| [Speechmatics](https://freetierfinder.com/tool/speechmatics) | $100 in free credits for pre-recorded and real-time speech-to-text; features included for free across Melia 1, Enhanced, Oak 1 Medical and Standard models. | No (stated on pricing page) | 2026-12-06 |
| [Suno](https://freetierfinder.com/tool/suno) | 50 credits a day on free models, standard features, upload up to 8 minutes of audio. | Not stated on pricing page | 2026-12-06 |
| [Udio](https://freetierfinder.com/tool/udio) | 10 daily credits plus a monthly limit of 100 credits for making AI songs. | Not stated on pricing page | 2026-12-06 |

### AI Chat

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [ChatGPT](https://freetierfinder.com/tool/chatgpt) | Unlimited text chats with GPT-6 (subject to abuse guardrails); limited uploads, image creation, voice, deep research and Codex, limited ChatGPT Work access on the desktop app, and the built-in browser. | Not stated on pricing page | 2026-12-06 |
| [Claude](https://freetierfinder.com/tool/claude) | Claude chat on web, desktop and mobile with web search, file creation, code execution, memory, connectors, Artifacts, and Claude Design, Slides and Docs. | No (stated on pricing page) | 2026-12-06 |
| [DeepSeek](https://freetierfinder.com/tool/deepseek) | Free chat with leading AI models in the official DeepSeek app, powered by DeepSeek's latest flagship model. | Not stated on pricing page | 2026-12-06 |
| [Google Gemini](https://freetierfinder.com/tool/google-gemini) | Gemini app with Flash-Lite (support docs: Auto model selection may send deeper prompts to Flash or Pro; with smart selection off, every reply uses Flash-Lite), image generation and editing, Deep Research, Gemini Live, Canvas, Gems, limited Google Flow access and 15 GB of storage. | Not stated on pricing page | 2026-12-06 |
| [Grok](https://freetierfinder.com/tool/grok) | Grok chat with limited chat requests and limited Grok Build agent requests. | Not stated on pricing page | 2026-12-06 |
| [Kimi](https://freetierfinder.com/tool/kimi) | Kimi chat and agent from Moonshot AI with 1 agent task at a time, 2 scheduled tasks, 2 projects and 500MB of project storage. | Not stated on pricing page | 2026-12-06 |
| [Microsoft Copilot](https://freetierfinder.com/tool/microsoft-copilot) | Copilot on web, desktop and mobile to research, create content and generate images, plus Word, Excel and PowerPoint free on the web. | Not stated on pricing page | 2026-12-06 |
| [Mistral Le Chat](https://freetierfinder.com/tool/mistral-le-chat) | Mistral's assistant (called Vibe on the pricing page) on web and mobile with limited messages, web searches and coding sessions, basic image generation and editing, and 100+ connectors. | Not stated on pricing page | 2026-12-06 |
| [Open WebUI](https://freetierfinder.com/tool/open-webui) | A self-hosted ChatGPT-style interface for local models through Ollama or any OpenAI-compatible API, with RAG, tools and multi-user support, able to run fully offline. | Not stated on pricing page | 2026-12-06 |
| [Poe](https://freetierfinder.com/tool/poe) | Points every day for chatting with bots and models on Poe; points reset every 24 hours. | Not stated on pricing page | 2026-12-06 |

### AI Coding

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Base44](https://freetierfinder.com/tool/base44) | Describe an app in plain English and Base44 builds it, with the database, user login and analytics included. The free plan gives 25 message credits and 100 integration credits a month for up to 5 apps. | Not stated on pricing page | 2026-12-06 |
| [Bolt.new](https://freetierfinder.com/tool/bolt-new) | Public and private projects, 300K tokens a day up to 1M a month, hosting, unlimited databases. | Not stated on pricing page | 2026-12-06 |
| [GitHub Copilot](https://freetierfinder.com/tool/github-copilot) | Models such as Claude Haiku 4.5 and GPT-5 mini, 2,000 code completions a month, limited chat and agent mode, and Copilot CLI. Copilot connectors (17 more added Dec 3, 2026, in public preview) work on every plan, including Free. | No (stated on pricing page) | 2026-12-06 |
| [Google Antigravity](https://freetierfinder.com/tool/google-antigravity) | The Antigravity agent app, CLI, IDE extensions and Python SDK with Gemini 4 Hydrogen and unlimited Tab completions, plus background agents, subagents, browser use and scheduled tasks. | Not stated on pricing page | 2026-12-06 |
| [JetBrains AI Free](https://freetierfinder.com/tool/jetbrains-ai-free) | The AI Free tier with 3 AI credits every 30 days in most JetBrains IDEs from version 2025.1. | Not stated on pricing page | 2026-12-06 |
| [Jules](https://freetierfinder.com/tool/jules) | 15 coding tasks per rolling 24 hours, up to 3 at once, on Gemini 2.5 Pro. | Not stated on pricing page | 2026-12-06 |
| [Junie Lite](https://freetierfinder.com/tool/junie-lite) | A free coding agent for routine work (renames, test scaffolds, dependency bumps) in JetBrains Air and Junie CLI. It switches on with your first request, and prompts and code stay on JetBrains' own servers. | No (stated on pricing page) | 2026-12-06 |
| [Kiro](https://freetierfinder.com/tool/kiro) | A perpetual free tier with 50 credits a month and access to open-weight models and Claude Sonnet 4.5. | Not stated on pricing page | 2026-12-06 |
| [Lovable](https://freetierfinder.com/tool/lovable) | 5 build credits a day (up to 30 a month), 20 Cloud credits a month, and 4 in-app AI credits to try. | No (stated on pricing page) | 2026-12-06 |
| [OpenAI Codex](https://freetierfinder.com/tool/openai-codex) | OpenAI's Codex coding agent on the ChatGPT Free plan for quick coding tasks, using GPT-6 Luna at Standard speed in the desktop app. | Not stated on pricing page | 2026-12-06 |
| [OpenCode](https://freetierfinder.com/tool/opencode) | The open-source OpenCode agent for your terminal, IDE or desktop, with limited-time free models on OpenCode Console (such as Beam Free, GLM-5.3-Flash Free, DeepSeek V4.1 Flash Free, MiMo-V2.6-Flash Free, Nemotron 3.5 Lightning Free and Big Pickle) or any provider's models through your own key. | Not stated on pricing page | 2026-12-06 |
| [Poolside](https://freetierfinder.com/tool/poolside) | Free developer access to Poolside-hosted inference: sign in to Poolside Platform and get an API key for the Laguna coding models, usable with the Poolside Agent CLI or the OpenAI-compatible API. | Not stated on pricing page | 2026-12-06 |
| [Replit](https://freetierfinder.com/tool/replit) | Daily Agent credits (up to a monthly cap), monthly credits for cloud usage, Lite builds and one free published app. | Not stated on pricing page | 2026-12-06 |
| [v0](https://freetierfinder.com/tool/v0) | $5 in one-time credits for new users, deploys to Vercel, Design Mode and GitHub sync. | Not stated on pricing page | 2026-12-06 |
| [Windsurf](https://freetierfinder.com/tool/windsurf) | Light quota to code with agents, limited model availability, unlimited inline edits and unlimited Tab completions. | Not stated on pricing page | 2026-12-06 |
| [Zed](https://freetierfinder.com/tool/zed) | The Zed code editor, free forever, with unlimited AI use through your own API keys or external agents like Claude Agent and Codex CLI. | Not stated on pricing page | 2026-12-06 |

### AI Image

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Adobe Firefly](https://freetierfinder.com/tool/adobe-firefly) | Free daily generations across image, video and audio, including models like Nano Banana and Luma Ray3.14. | Not stated on pricing page | 2026-12-06 |
| [Bing Image Creator](https://freetierfinder.com/tool/bing-image-creator) | AI image generation and editing with Microsoft's MAI image models, 15 fast creations a day and slower standard creations after that. | Not stated on pricing page | 2026-12-06 |
| [Ideogram](https://freetierfinder.com/tool/ideogram) | 30 credits each week when you sign in with Google, Apple or Microsoft. | Not stated on pricing page | 2026-12-06 |
| [Krea](https://freetierfinder.com/tool/krea) | 100 compute units a day. | Not stated on pricing page | 2026-12-06 |
| [Leonardo.ai](https://freetierfinder.com/tool/leonardo-ai) | 150 fast tokens a day for image and video generation, 1 personal collection. | Not stated on pricing page | 2026-12-06 |
| [Magnific](https://freetierfinder.com/tool/magnific) | Up to 20 AI image generations a day with Magnific's in-house model and 10 free stock downloads a day. | Not stated on pricing page | 2026-12-06 |
| [Microsoft Designer](https://freetierfinder.com/tool/microsoft-designer) | Monthly credits to create images, stickers, greeting cards, invitations, wallpapers and other designs with AI, plus AI image editing, background blur or removal, cropping, text and resizing. | Not stated on pricing page | 2026-12-06 |
| [Playground](https://freetierfinder.com/tool/playground) | Up to 5 images every 3 hours, 6 monthly credits, 2 downloads a day, commercial use license. | Not stated on pricing page | 2026-12-06 |
| [Recraft](https://freetierfinder.com/tool/recraft) | 3 generations per style a day, 3 image uploads a day, up to 2 images per generation, basic editing tools and custom styles. | Not stated on pricing page | 2026-12-06 |

### AI Research

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Consensus](https://freetierfinder.com/tool/consensus) | Limited usage to try Consensus on a few questions in the app or in your AI tools, including higher-effort analysis. | Not stated on pricing page | 2026-12-06 |
| [Elicit](https://freetierfinder.com/tool/elicit) | Unlimited search over 138M+ papers, unlimited summaries and chat with papers, limited Research Agent use. | Not stated on pricing page | 2026-12-06 |
| [Gemini Notebook](https://freetierfinder.com/tool/gemini-notebook) | Up to 100 notebooks with 50 sources each and access to Google's Gemini models; usage refreshes every 5 hours until you reach a weekly limit. | Not stated on pricing page | 2026-12-06 |
| [Paperguide](https://freetierfinder.com/tool/paperguide) | 1,500 AI credits a month for the research agent, literature review and deep research reports, AI writer and chat with PDF, plus Zotero and Mendeley import. | Not stated on pricing page | 2026-12-06 |
| [ResearchRabbit](https://freetierfinder.com/tool/researchrabbit) | Search across 320+ million articles, share your collections, search from multiple seeds and import from Zotero and other reference managers. | Not stated on pricing page | 2026-12-06 |
| [Semantic Scholar](https://freetierfinder.com/tool/semantic-scholar) | Free search and discovery across scientific papers from Ai2, with Semantic Reader, research feeds and access to its API and datasets. | Not stated on pricing page | 2026-12-06 |
| [Undermind](https://freetierfinder.com/tool/undermind) | AI chat, deep searches and reports over the research literature, shared workspaces and connections to agents such as Claude and ChatGPT. | Not stated on pricing page | 2026-12-06 |

### AI Search

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Brave Search API](https://freetierfinder.com/tool/brave-search-api) | $5 in free credits every month, applied automatically, for web search and LLM-context endpoints. | Yes (stated on pricing page) | 2026-12-06 |
| [Cloudflare AI Search](https://freetierfinder.com/tool/cloudflare-ai-search) | Each month: 5 million ingestion tokens, 10 GB-month of storage, 1,000 semantic queries and 1,000 full-text queries for retrieval (RAG) search. | Not stated on pricing page | 2026-12-06 |
| [Exa](https://freetierfinder.com/tool/exa) | $10 in free credits every month plus a $10 onboarding bonus, access to all endpoints, MCP server and 50+ integrations. | No (stated on pricing page) | 2026-12-06 |
| [Perplexity](https://freetierfinder.com/tool/perplexity) | Practically unlimited basic searches, 3 Pro Searches a day, 1 Research query a month, limited basic file uploads and search history. Perplexity picks the model for each query. | Not stated on pricing page | 2026-12-06 |
| [Serper](https://freetierfinder.com/tool/serper) | A fast Google Search results API (web, images, news, maps, places, shopping, scholar and more) for AI agents and apps, with 2,500 free queries. | No (stated on pricing page) | 2026-12-06 |
| [Tavily](https://freetierfinder.com/tool/tavily) | 1,000 API credits a month. | No (stated on pricing page) | 2026-12-06 |
| [You.com API](https://freetierfinder.com/tool/you-com-api) | Real-time web and news search for AI agents through the You.com MCP server, up to 100 queries a day. | No | 2026-12-06 |

### AI Video

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Creatify](https://freetierfinder.com/tool/creatify) | 10 credits a month, enough for up to 2 video ads or 20 image ads, with 300 AI actors, the free AI models and 40 ad templates. | Not stated on pricing page | 2026-12-06 |
| [Fliki](https://freetierfinder.com/tool/fliki) | Turn ideas, scripts, blog posts or slides into videos with 300 voices in 80+ languages, stock media and AI images, at 720p. | No | 2026-12-06 |
| [Google Flow](https://freetierfinder.com/tool/google-flow) | 50 Google Flow credits a day without a subscription, for video and image generation and the Google Flow Agent. | Not stated on pricing page | 2026-12-06 |
| [Google Vids](https://freetierfinder.com/tool/google-vids) | AI video clips, AI avatars including a personal avatar, AI voice-overs and image generation in Google Vids, drawn from a monthly allowance. | Not stated on pricing page | 2026-12-06 |
| [HeyGen](https://freetierfinder.com/tool/heygen) | 3 videos a month up to 1 minute each, Avatar IV, 500+ stock avatars, 1 custom avatar. | No (stated on pricing page) | 2026-12-06 |
| [Kling AI](https://freetierfinder.com/tool/kling-ai) | The $0 Basic plan, with free credits you claim each month when you log in (valid for 31 days), one video per generation and up to 30 saved elements. | Not stated on pricing page | 2026-11-22 |
| [Lumen5](https://freetierfinder.com/tool/lumen5) | Turn a blog post, script or idea into a video: 5 videos a month, up to 2 minutes each in 720p, with automated captions, templates, stock media and 24 AI voiceover minutes a year. | No (stated on pricing page) | 2026-12-06 |
| [Opus Clip](https://freetierfinder.com/tool/opus-clip) | 60 credits a month for AI-made clips up to 1080p, with auto reframe, AI captions with emoji and keyword highlights, auto hook and one brand template. | No (stated on pricing page) | 2026-12-06 |
| [PixVerse](https://freetierfinder.com/tool/pixverse) | The $0 Basic plan gives 60 initial credits and 30 daily credits for making AI videos up to 540P. | Not stated on pricing page | 2026-12-06 |
| [Runway](https://freetierfinder.com/tool/runway) | 125 one-time credits, a selection of generative models, 5 GB asset storage. | Not stated on pricing page | 2026-12-06 |
| [Synthesia](https://freetierfinder.com/tool/synthesia) | Make AI avatar videos with stock avatars in 140+ languages: 10 minutes of video creation or dubbing, 3 survey responses and 500 credits a month, shared by link. | No (stated on pricing page) | 2026-12-06 |
| [VideoByPrompt](https://freetierfinder.com/tool/videobyprompt) | One AI video a day from a text prompt or a start image, 4 to 30 seconds long, at 480p, 720p or 1080p, with no watermark added by the site. | No (no account needed, per the site) | 2026-12-06 |

### Analytics

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Amplitude](https://freetierfinder.com/tool/amplitude) | Product analytics, session replay and feature flags for 2M events a month with unlimited seats. | No (stated on pricing page) | 2026-12-06 |
| [Cloudflare Web Analytics](https://freetierfinder.com/tool/cloudflare-web-analytics) | Free, privacy-first website analytics for up to 10 sites that are not proxied through Cloudflare, or unlimited sites that are. | Not stated on pricing page | 2026-12-06 |
| [Google Analytics](https://freetierfinder.com/tool/google-analytics) | Google Analytics tools free of charge. | Not stated on pricing page | 2026-12-06 |
| [Hotjar](https://freetierfinder.com/tool/hotjar) | 200k monthly sessions, 1 project, replays, heatmaps, funnels, basic surveys. | Not stated on pricing page | 2026-12-06 |
| [Microsoft Clarity](https://freetierfinder.com/tool/microsoft-clarity) | Session recordings, heatmaps, AI summaries and AI chat, free forever. | Not stated on pricing page | 2026-12-06 |
| [Mixpanel](https://freetierfinder.com/tool/mixpanel) | Up to 1M events a month, 10K session replays, unlimited seats. | No (stated on pricing page) | 2026-12-06 |
| [Plausible](https://freetierfinder.com/tool/plausible) | Plausible Community Edition: free, self-hosted, AGPL-licensed analytics. | No (stated on pricing page) | 2026-12-06 |
| [PostHog](https://freetierfinder.com/tool/posthog) | Each month: 1M analytics events, 5K session recordings, 1M feature-flag requests and 100K error-tracking exceptions. | No (stated on pricing page) | 2026-12-06 |
| [Semrush](https://freetierfinder.com/tool/semrush) | Try Semrush's SEO tools, such as keyword research and competitor analysis, with 10 reports a day across the main tools and 1 demo project. | No (stated on pricing page) | 2026-12-06 |
| [Simple Analytics](https://freetierfinder.com/tool/simple-analytics) | Privacy-friendly, EU-hosted analytics for up to 5 websites, keeping the latest month of data. | No (stated on pricing page) | 2026-12-06 |
| [Statcounter](https://freetierfinder.com/tool/statcounter) | Traffic trend charts, an analytics dashboard, real-time visitor feeds and email reports for up to 5,000 sessions a month. | No (stated on pricing page) | 2026-12-06 |
| [Statsig](https://freetierfinder.com/tool/statsig) | Feature flags, A/B tests, product and web analytics and session replays with unlimited seats and 2M events a month. | No (stated on pricing page) | 2026-12-06 |
| [Umami Cloud](https://freetierfinder.com/tool/umami-cloud) | Hosted, cookie-free web analytics for 1 website with up to 100K events a month and 6 months of data. | Not stated on pricing page | 2026-12-06 |

### Automation

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Activepieces](https://freetierfinder.com/tool/activepieces) | 1,000 credits a month, unlimited flows, up to 5 users, plus agents, tables, MCPs and API access. | No (stated on pricing page) | 2026-12-06 |
| [IFTTT](https://freetierfinder.com/tool/ifttt) | 1,000 credits a month to run Applets, unlimited Applets, every feature unlocked and all 1,000+ services and integrations. | Not stated on pricing page | 2026-12-06 |
| [Make](https://freetierfinder.com/tool/make) | 1,000 credits a month, no-code visual workflow builder, 3,500+ apps, routers and filters, 1 MB data storage and 1 data store. | Not stated on pricing page | 2026-12-06 |
| [n8n](https://freetierfinder.com/tool/n8n) | Self-hosted n8n Community Edition; hosted n8n Cloud offers a free trial with 800 Assistant credits and 1,000 executions. | No (stated on pricing page) | 2026-12-06 |
| [Pipedream](https://freetierfinder.com/tool/pipedream) | Every feature in development: managed auth for 3,000+ APIs, 10,000+ prebuilt tools and triggers, MCP servers, and unlimited team members. | No (stated on pricing page) | 2026-11-10 |
| [Windmill](https://freetierfinder.com/tool/windmill) | Self-host Windmill free with unlimited executions for scripts, flows and apps. | Not stated on pricing page | 2026-12-06 |
| [Zapier](https://freetierfinder.com/tool/zapier) | Zaps, Tables and Forms, with 100 tasks a month. | Not stated on pricing page | 2026-12-06 |

### Commerce

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Gumroad](https://freetierfinder.com/tool/gumroad) | No monthly fee; Gumroad acts as merchant of record and handles sales tax. | Not stated on pricing page | 2026-12-06 |
| [Ko-fi](https://freetierfinder.com/tool/ko-fi) | Accept simple tips with no Ko-fi service fee; memberships, shop sales and commissions use the $0 Contributor option with a 5% fee. | Not stated on pricing page | 2026-12-06 |
| [Lemon Squeezy](https://freetierfinder.com/tool/lemon-squeezy) | No monthly charge for ecommerce features; merchant of record. | No (stated on pricing page) | 2026-12-06 |
| [Payhip](https://freetierfinder.com/tool/payhip) | All features, unlimited products and unlimited revenue for digital downloads, courses, coaching and memberships. | No (stated on pricing page) | 2026-12-06 |
| [Stripe](https://freetierfinder.com/tool/stripe) | No setup or monthly fees. | Not stated on pricing page | 2026-12-06 |
| [Systeme.io](https://freetierfinder.com/tool/systeme-io) | Run sales funnels, unlimited email sends, one online course, one blog and a custom domain for up to 2,000 contacts, with no end date. | No | 2026-12-06 |
| [Wave](https://freetierfinder.com/tool/wave) | Unlimited estimates, invoices, bills and bookkeeping records, optional online payments and invoicing on mobile. | Not stated on pricing page | 2026-12-06 |
| [Zoho Invoice](https://freetierfinder.com/tool/zoho-invoice) | Tax-compliant invoices, quotes, recurring invoices, payment reminders, expense tracking, time tracking, a customer portal and 24/5 email and voice support, with no ads. | Not stated on pricing page | 2026-12-06 |

### Customer Support

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Chatwoot](https://freetierfinder.com/tool/chatwoot) | A live chat inbox for up to 2 agents and 500 conversations a month on the cloud Hacker plan. | Not stated on pricing page | 2026-12-06 |
| [Crisp](https://freetierfinder.com/tool/crisp) | A website chat widget, a shared inbox, 2 seats, mobile apps, chat SDKs, a contact form, e-commerce integrations (Shopify, WooCommerce and more) and push notifications. | Not stated on pricing page | 2026-12-06 |
| [ReplyCleverly](https://freetierfinder.com/tool/replycleverly) | An AI customer-communication assistant for one business on your website, with 50 AI credits a month and a 5 MB knowledge base. | No (stated on pricing page) | 2026-12-06 |
| [tawk.to](https://freetierfinder.com/tool/tawk-to) | Live chat for your website that stays free for life if you keep the small "Powered by tawk.to" branding. | Not stated on pricing page | 2026-12-06 |
| [Tidio](https://freetierfinder.com/tool/tidio) | A website live chat and help desk with 50 billable conversations, 50 one-time Lyro AI agent conversations and 100 Flows automation visitors. | Not stated on pricing page | 2026-12-06 |

### Database

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Aiven](https://freetierfinder.com/tool/aiven) | A managed PostgreSQL database with no time limit, plus free plans for MySQL, OpenSearch, Kafka and Valkey. | Not stated on pricing page | 2026-12-06 |
| [Appwrite](https://freetierfinder.com/tool/appwrite) | 1 database, 1 bucket and 2 functions per project, with 5 GB bandwidth, 2 GB storage, 750K executions and 75K monthly active users shared across up to 2 projects. | Not stated on pricing page | 2026-12-06 |
| [Cloudflare D1](https://freetierfinder.com/tool/cloudflare-d1) | 5 million rows read and 100,000 rows written a day, with 5 GB of total storage, on the Workers Free plan. | Not stated on pricing page | 2026-12-06 |
| [Convex](https://freetierfinder.com/tool/convex) | 1M function calls, 0.5 GB of database storage and 1 GB of file storage included, with auth, crons, text and vector search. | Not stated on pricing page | 2026-12-06 |
| [Firebase](https://freetierfinder.com/tool/firebase) | Spark plan with no-cost usage limits across Firestore, Auth, Hosting and more. | No (stated on pricing page) | 2026-12-06 |
| [Hasura DDN](https://freetierfinder.com/tool/hasura-ddn) | Instant GraphQL and Relay APIs over your databases and code, with filtering, aggregations and field-level auth, on Hasura's global edge network: unlimited models, 1 developer. | Not stated on pricing page | 2026-12-06 |
| [MongoDB Atlas](https://freetierfinder.com/tool/mongodb-atlas) | Free forever cluster with 512 MB storage, shared RAM and vCPU. | Not stated on pricing page | 2026-12-06 |
| [Neon](https://freetierfinder.com/tool/neon) | 100 projects, 100 CU-hours a month per project, 1 GB storage per project, 5 GB object storage. | No (stated on pricing page) | 2026-12-06 |
| [Nhost](https://freetierfinder.com/tool/nhost) | One backend project with a 1 GB Postgres database, 1 GB storage, 5 GB egress, auth, functions and realtime APIs. | Not stated on pricing page | 2026-12-06 |
| [Pinecone](https://freetierfinder.com/tool/pinecone) | Starter plan with database, inference and assistant for small apps. | Not stated on pricing page | 2026-12-06 |
| [PocketBase](https://freetierfinder.com/tool/pocketbase) | An open-source Go backend in a single executable: embedded SQLite database, realtime subscriptions, user auth, file storage and an admin dashboard. | Not stated on pricing page | 2026-12-06 |
| [Prisma Postgres](https://freetierfinder.com/tool/prisma-postgres) | Prisma Postgres with 200k operations a month, 2 GB of storage and 50 databases, plus Prisma Compute with 1M requests and 10 GB outbound bandwidth a month. | No (stated on pricing page) | 2026-12-06 |
| [Qdrant Cloud](https://freetierfinder.com/tool/qdrant-cloud) | A managed single-node vector database cluster (0.5 vCPU, 1 GB RAM, 4 GB disk) with free cloud inference on selected models. | Not stated on pricing page | 2026-12-06 |
| [Redis Cloud](https://freetierfinder.com/tool/redis-cloud) | A managed Redis database of up to 30 MB on AWS, Azure or Google Cloud. | Not stated on pricing page | 2026-12-06 |
| [Supabase](https://freetierfinder.com/tool/supabase) | Unlimited API requests, 50,000 MAU, 500 MB database, 5 GB egress, 1 GB file storage. | Not stated on pricing page | 2026-12-06 |
| [Tinybird](https://freetierfinder.com/tool/tinybird) | Real-time analytics on managed ClickHouse with SQL API endpoints, 10 GB storage and 1,000 requests a day. | No (stated on pricing page) | 2026-12-06 |
| [Turso](https://freetierfinder.com/tool/turso) | 100 databases, 5 GB storage, 500M rows read and 10M rows written a month, 3 GB syncs. | No (stated on pricing page) | 2026-12-06 |
| [Upstash](https://freetierfinder.com/tool/upstash) | 1 free Redis database: 250 MB data, 10 GB bandwidth and 500K commands a month. | Not stated on pricing page | 2026-12-06 |
| [Weaviate Cloud](https://freetierfinder.com/tool/weaviate-cloud) | A managed vector and AI database cluster with 100,000 objects, 1 GB memory and 10 GB disk, plus 2,000 embedding requests a day. | No (stated on pricing page) | 2026-12-06 |
| [Zilliz Cloud](https://freetierfinder.com/tool/zilliz-cloud) | A free managed Milvus vector database cluster with 5 GB of storage (about 1M 768-dimension vectors), 2.5 million vCUs a month and up to 5 collections. | No | 2026-12-06 |

### Design

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Adobe Express](https://freetierfinder.com/tool/adobe-express) | 100,000+ templates, 1M+ Adobe Stock assets, 4,000+ fonts, standard photo, video and document editing, 5 GB storage and free daily AI generations. | No (stated on pricing page) | 2026-12-06 |
| [Canva](https://freetierfinder.com/tool/canva) | Easy drag-and-drop editor, 1,000+ design types, 1.6M+ templates, 4.7M+ photos, videos, graphics and audio, 1 Brand Kit (3 colors), 5 GB cloud storage, access to Affinity and a limited AI allowance. | Not stated on pricing page | 2026-12-06 |
| [Figma](https://freetierfinder.com/tool/figma) | Unlimited drafts, UI kits and templates, 150 AI credits a day up to 500 a month. | Not stated on pricing page | 2026-12-06 |
| [Gamma](https://freetierfinder.com/tool/gamma) | 400 AI credits at signup, up to 10 slides per prompt, and export to PDF, PPTX, PNG and Google Slides. | No (stated on pricing page) | 2026-12-06 |
| [Napkin](https://freetierfinder.com/tool/napkin) | 500 AI credits a week (about 1 credit per word). | Not stated on pricing page | 2026-12-06 |
| [Penpot](https://freetierfinder.com/tool/penpot) | The full Penpot design and prototyping tool on the hosted Professional plan, or self-hosted. | Not stated on pricing page | 2026-12-06 |
| [Photopea](https://freetierfinder.com/tool/photopea) | Full browser photo editor that runs locally, no uploads. | Not stated on pricing page | 2026-12-06 |
| [Pitch](https://freetierfinder.com/tool/pitch) | Unlimited presentations, custom templates, sharing links and 500 AI credits to try Pitch's AI. Up to 5 members can work in one free workspace, plus 2 outside guests. PDF exports carry Pitch branding. | Not stated on pricing page | 2026-12-06 |
| [Presentations.AI](https://freetierfinder.com/tool/presentations-ai) | Make a slide deck from a prompt with the starter AI model and agent: 200 credits and decks of up to 20 slides. | Not stated on pricing page | 2026-12-06 |
| [Spline](https://freetierfinder.com/tool/spline) | A browser 3D and 2D design tool for interactive scenes you can publish to the web, with the Spline Library and unlimited viewers. | Not stated on pricing page | 2026-12-06 |
| [TeslaWraps](https://freetierfinder.com/tool/teslawraps) | A browser editor and 3D preview for Tesla Paint Shop wraps with your own images, free watermarked PNG downloads of featured designs, and 10 credits when you create an account. | Not stated on pricing page | 2026-12-06 |
| [Visme](https://freetierfinder.com/tool/visme) | Visme's editor and every AI tool with no time limit: unlimited drafts, up to 5 collaborators, 500 MB of storage and 10 AI credits a month. | No (stated on pricing page) | 2026-12-06 |

### Dev Hosting

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Bitbucket](https://freetierfinder.com/tool/bitbucket) | Git hosting with Bitbucket Pipelines CI/CD for teams of up to 5 users. | Not stated on pricing page | 2026-10-31 |
| [Cloudflare Pages](https://freetierfinder.com/tool/cloudflare-pages) | Site hosting with 500 builds a month, up to 20,000 files per site and 25 MiB per file. | Not stated on pricing page | 2026-12-06 |
| [Cloudflare Workers](https://freetierfinder.com/tool/cloudflare-workers) | Limited usage of Workers, Pages Functions, Workers KV and Hyperdrive. | Not stated on pricing page | 2026-12-06 |
| [Coolify](https://freetierfinder.com/tool/coolify) | Open-source, self-hosted PaaS that deploys apps, databases and one-click services to your own servers, with unlimited servers, deployments, teams and members. | Not stated on pricing page | 2026-12-06 |
| [Deno Deploy](https://freetierfinder.com/tool/deno-deploy) | Serverless hosting for JavaScript and TypeScript apps with 1M requests and 20 GiB of egress a month and 5 custom domains. | Not stated on pricing page | 2026-12-06 |
| [Dokku](https://freetierfinder.com/tool/dokku) | A self-hosted, Heroku-style platform: git push to deploy with buildpacks or Dockerfiles, nginx routing, background processes and cron. | Not stated on pricing page | 2026-12-06 |
| [GitHub](https://freetierfinder.com/tool/github) | Unlimited public and private repositories, 2,000 CI/CD minutes a month (free for public repos). | Not stated on pricing page | 2026-12-06 |
| [GitHub Pages](https://freetierfinder.com/tool/github-pages) | Static hosting from a GitHub repo; sites up to 1 GB with a 100 GB/month soft bandwidth limit. | Not stated on pricing page | 2026-12-06 |
| [GitLab](https://freetierfinder.com/tool/gitlab) | GitLab.com Free for personal projects and open source, 5 users per top-level group. | No (stated on pricing page) | 2026-12-06 |
| [InfinityFree](https://freetierfinder.com/tool/infinityfree) | Host a website, including WordPress, with PHP, MySQL and free SSL: 5 GB disk space, unlimited bandwidth, a free subdomain or your own domain, and no ads on your site. | No (stated on pricing page) | 2026-12-06 |
| [Kamal](https://freetierfinder.com/tool/kamal) | Deploy containerized web apps to any servers, cloud or bare metal, with zero-downtime deploys via kamal-proxy; the tool 37signals uses to run HEY and its other apps. | Not stated on pricing page | 2026-12-06 |
| [Leapcell](https://freetierfinder.com/tool/leapcell) | Deploy up to 20 projects (Next.js, Python, Go, Rust and more) with up to 3 vCPUs and 4 GB RAM each and 100,000 serverless invocations a month. | Not stated on pricing page | 2026-12-06 |
| [Modal](https://freetierfinder.com/tool/modal) | $30 in free compute credits every month on the Starter plan, 3 workspace seats, 100 containers with 10 GPU concurrency, scheduled and web functions (limited), and 1 TiB of free network egress a month. | Not stated on pricing page | 2026-12-06 |
| [Neocities](https://freetierfinder.com/tool/neocities) | A free website at yourname.neocities.org with 1 GB of storage, 200 GB of bandwidth, SSL, a built-in site editor and no ads. | Not stated on pricing page | 2026-12-06 |
| [Netlify](https://freetierfinder.com/tool/netlify) | Deploys, deploy previews, custom domains with SSL, functions, database, blob storage, CDN; 300 credits a month. | Not stated on pricing page | 2026-12-06 |
| [Northflank](https://freetierfinder.com/tool/northflank) | The free Sandbox: 2 services, 2 jobs and 1 database with up to $20 a month of resources on Northflank Cloud, always on with no sleeping, plus 1 bring-your-own-cloud cluster of up to 12 vCPU and 48 GB. | No (stated on pricing page) | 2026-12-06 |
| [Oracle Cloud Always Free](https://freetierfinder.com/tool/oracle-cloud-always-free) | Always Free Arm compute equal to 2 OCPUs and 12 GB of memory, AMD micro VMs, an Autonomous AI Database, 200 GB of block storage and 10 TB a month of outbound data. | Yes (stated on pricing page) | 2026-12-06 |
| [PythonAnywhere](https://freetierfinder.com/tool/pythonanywhere) | Run Python in your browser with no install and publish one web app (Flask or Django, for example) at your-username.pythonanywhere.com. The Beginner account has up to 2 consoles and 512 MB of storage. | Not stated on pricing page | 2026-12-06 |
| [Railway](https://freetierfinder.com/tool/railway) | A 30-day trial with $5 in credits, then $1 a month of free usage for small apps, up to 1 vCPU and 0.5 GB RAM per service. | No (stated on pricing page) | 2026-12-06 |
| [Render](https://freetierfinder.com/tool/render) | 750 free instance hours a month for web services, plus a free Postgres database with 1 GB of storage. | Not stated on pricing page | 2026-12-06 |
| [Sevalla](https://freetierfinder.com/tool/sevalla) | Deploy static sites from GitHub, GitLab or Bitbucket to a global edge network: up to 100 sites, 600 build minutes and 100GB of bandwidth a month, with preview deploys for pull requests. | Not stated on pricing page | 2026-12-06 |
| [Surge](https://freetierfinder.com/tool/surge) | Static site publishing from the CLI with unlimited projects, free custom domains with automatic certificates, previews, the last 100 revisions with instant rollback, and scoped tokens for CI and agents. | Not stated on pricing page | 2026-12-06 |
| [Val Town](https://freetierfinder.com/tool/val-town) | Write a small script in the browser and it runs in the cloud as an API, a scheduled job or an email handler. Free includes unlimited public vals, 100,000 runs a day, cron every 15 minutes and MCP integration. | Not stated on pricing page | 2026-12-06 |
| [Vercel](https://freetierfinder.com/tool/vercel) | Hobby: deploy from Git with CI/CD, CDN, firewall, DDoS mitigation and fluid compute. | Not stated on pricing page | 2026-12-06 |

### Dev Tools

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Ably](https://freetierfinder.com/tool/ably) | Realtime pub/sub messaging with any Ably product for up to 500 monthly active users a month, with 1 month of message retention. | Not stated on pricing page | 2026-12-06 |
| [Adalo](https://freetierfinder.com/tool/adalo) | Build and test as many no-code apps as you like, with 5 prompts a month to Adalo's AI builder (Ada), one free app build and 500 records per app. | No (stated on pricing page) | 2026-12-06 |
| [Algolia](https://freetierfinder.com/tool/algolia) | Hosted search and recommendations API with 10K search requests a month and 50K records. | No (stated on pricing page) | 2026-12-06 |
| [Apify](https://freetierfinder.com/tool/apify) | Run ready-made scrapers and AI agent tools from Apify Store, or your own Actors, with $5 of usage every month. | No (stated on pricing page) | 2026-12-06 |
| [Appsmith](https://freetierfinder.com/tool/appsmith) | A low-code internal-tool builder on cloud or self-hosted: unlimited apps, up to 5 cloud users, 5 workspaces, Git version control for 3 repos, Google SSO, public apps and community support. | Not stated for the Free plan (FAQ: no credit card required to start a 15-day Business trial) | 2026-12-06 |
| [Arize AX](https://freetierfinder.com/tool/arize-ax) | Hosted tracing, evaluations and monitoring for LLM apps and agents: 25,000 spans and 1 GB of ingestion a month, unlimited users and evals. | No (stated on pricing page) | 2026-12-06 |
| [Auth0](https://freetierfinder.com/tool/auth0) | Authentication with passwordless, social logins and passkeys for up to 25,000 monthly active users. | No (stated on pricing page) | 2026-12-06 |
| [Axiom](https://freetierfinder.com/tool/axiom) | Logs, events and traces with 500 GB a month of data loading, 10 GB-hours of query compute, 25 GB storage, full APL queries and all integrations. | No (stated on pricing page) | 2026-12-06 |
| [Better Stack](https://freetierfinder.com/tool/better-stack) | Uptime monitoring, status page, error tracking and logs with 10 monitors and 100,000 exceptions a month. | Not stated on pricing page | 2026-12-06 |
| [Braintrust](https://freetierfinder.com/tool/braintrust) | AI evals, tracing and playgrounds with unlimited users and projects, $10 in model credits, 1 GB processed data and 10k scores. | No (stated on pricing page) | 2026-12-06 |
| [Browserbase](https://freetierfinder.com/tool/browserbase) | Headless cloud browsers for AI agents and scraping: 3 concurrent browsers, 1 browser hour, 3 agent runs, 1,000 Search and 1,000 Fetch API calls, and $5 of model tokens. | Not stated on pricing page | 2026-12-06 |
| [Bruno](https://freetierfinder.com/tool/bruno) | An open-source API client for HTTP, REST, GraphQL and gRPC with testing, scripting, secret management, code generation and an unlimited collection runner; collections live as files you can keep in Git. | Not stated on pricing page | 2026-12-06 |
| [Bubble](https://freetierfinder.com/tool/bubble) | Build a web app with Bubble's visual editor and AI: 500 AI credits a month, 50K workload units a month, the API connector and the web debugger. | Not stated on pricing page | 2026-12-06 |
| [Budibase](https://freetierfinder.com/tool/budibase) | Self-host Budibase for free with unlimited users, apps, agents, automations and requests. | Not stated on pricing page | 2026-12-06 |
| [Checkly](https://freetierfinder.com/tool/checkly) | Uptime and synthetic monitoring with 10 uptime monitors, 10,000 API check runs and 1,000 Playwright browser check runs a month, plus email, Slack and webhook alerts. | No (stated on pricing page) | 2026-12-06 |
| [CircleCI](https://freetierfinder.com/tool/circleci) | Hosted CI/CD on Docker, Linux, Windows, Arm and macOS with up to 6,000 build minutes a month. | No credit card required | 2026-12-06 |
| [Clerk](https://freetierfinder.com/tool/clerk) | Unlimited apps, 50,000 MRU per app, up to 3 dashboard seats. | No (stated on pricing page) | 2026-12-06 |
| [Cloudflare Tunnel](https://freetierfinder.com/tool/cloudflare-tunnel) | Publish a local or private web app, API or SSH server through Cloudflare with the cloudflared daemon: outbound-only encrypted connections, no public IP or open inbound ports. | Not stated on pricing page | 2026-12-06 |
| [Codeberg](https://freetierfinder.com/tool/codeberg) | Git repositories, issues, pull requests, packages and Codeberg Pages hosting for free/libre software projects, run by the non-profit Codeberg e.V. | Not stated on pricing page | 2026-12-06 |
| [Codecov](https://freetierfinder.com/tool/codecov) | Code coverage reports, PR comments and status checks; unlimited for public repos. | Not stated on pricing page | 2026-12-06 |
| [CodePen](https://freetierfinder.com/tool/codepen) | Write HTML, CSS and JavaScript side by side and see the result live, then share it with a link. Free gives unlimited public Pens with up to 3 files each. | Not stated on pricing page | 2026-12-06 |
| [Composio](https://freetierfinder.com/tool/composio) | Connect AI agents to 2,000+ apps with managed auth: 10,000 tool calls a month for up to 3 members, plus $2 in credits (one time). | No (stated on pricing page) | 2026-12-06 |
| [CoreWeave Forge](https://freetierfinder.com/tool/coreweave-forge) | Hosted tracing, evaluations, scorers and experiment tracking for personal AI projects, with up to 5 model seats, 5 GB of storage and 1 GB of Weave data ingestion a month. | Not stated on pricing page | 2026-12-06 |
| [Courier](https://freetierfinder.com/tool/courier) | Multi-channel notification delivery with 10,000 sends a month, journeys and broadcasts, an MCP server, CLI and SDKs, and Google or GitHub SSO. | Not stated on pricing page | 2026-12-06 |
| [Cronitor](https://freetierfinder.com/tool/cronitor) | Cron job, heartbeat, website and API monitoring for up to 5 monitors, with email and Slack alerts and a basic status page. | Not stated on pricing page | 2026-12-06 |
| [Daily](https://freetierfinder.com/tool/daily) | WebRTC video and audio call infrastructure with the first 10,000 minutes each month free and no extra charge for HD video. | Not stated on pricing page | 2026-12-06 |
| [Deepnote](https://freetierfinder.com/tool/deepnote) | Python and SQL notebooks in the browser, like Jupyter with charts and dashboards built in. Free gives up to 3 editors, 5 projects and unlimited Basic machines with 5 GB RAM and 2 vCPUs. | Not stated on pricing page | 2026-12-06 |
| [Descope](https://freetierfinder.com/tool/descope) | All auth methods, RBAC, MFA and session management for 7,500 monthly active users and 10 tenants, with 3 SSO connections and no Descope watermark. | Not stated on pricing page | 2026-12-06 |
| [Docker](https://freetierfinder.com/tool/docker) | Docker Desktop, Engine with Kubernetes, Docker Hub, Scout and Debug for 1 user. | Not stated on pricing page | 2026-12-06 |
| [E2B](https://freetierfinder.com/tool/e2b) | Isolated cloud sandboxes where AI agents can run code, with a $100 one-time usage credit, sessions up to 1 hour and 10 sandboxes at once. | Mixed: pricing page says no credit card required, but some accounts are asked for a one-time $5 verification payment | 2026-12-06 |
| [Expo](https://freetierfinder.com/tool/expo) | Build your React Native app for iPhone and Android in the cloud, submit it to the app stores and push updates. Free covers up to 15 Android and 15 iOS builds a month, 60 CI/CD minutes and updates to 1,000 monthly users. | Not stated on pricing page | 2026-12-06 |
| [Firecrawl](https://freetierfinder.com/tool/firecrawl) | 1,000 credits a month (500 searches or 1,000 pages), 2 concurrent requests. | No (stated on pricing page) | 2026-12-06 |
| [Flagsmith](https://freetierfinder.com/tool/flagsmith) | Feature flag management with unlimited flags, environments, identities and segments, API access and up to 50,000 requests a month. | Not stated on pricing page | 2026-12-06 |
| [FlutterFlow](https://freetierfinder.com/tool/flutterflow) | One Free subscription for FlutterFlow and FlutterFlow Studio: a visual builder with 1K+ templates, 2 Studio projects, Firebase and Supabase, web deployment (up to 2 free subdomains) and a shared free AI allowance. | Not stated on pricing page | 2026-12-06 |
| [Forgejo](https://freetierfinder.com/tool/forgejo) | A lightweight, self-hostable Git forge with repositories, issues, pull requests, packages and CI (Forgejo Actions), stewarded by the non-profit Codeberg e.V. | Not stated on pricing page | 2026-12-06 |
| [Frontegg](https://freetierfinder.com/tool/frontegg) | Hosted login and user management for up to 7,500 monthly active users, with 5 SSO/SCIM enterprise connections, unlimited organizations and a custom domain. | Not stated on pricing page | 2026-12-06 |
| [GameMaker](https://freetierfinder.com/tool/gamemaker) | The full 2D game engine with GX Games, desktop, web and mobile exports under a non-commercial licence. From January 1, 2027, games made on the new GMRT runtime can be sold on desktop, mobile, web and GX Games without buying a licence. | Not stated on pricing page | 2026-12-06 |
| [GitHub Codespaces](https://freetierfinder.com/tool/github-codespaces) | GitHub Free personal accounts get 120 hrs of Codespaces compute time and 15 GB-month of storage every month. | No (stated on pricing page) | 2026-12-06 |
| [Glide](https://freetierfinder.com/tool/glide) | AI app builder for internal business apps from a spreadsheet, prompt or file, with 10 projects and 2 team members. | Not stated on pricing page | 2026-12-06 |
| [Google Colab](https://freetierfinder.com/tool/google-colab) | Hosted Jupyter notebooks free of charge, with very limited access to GPUs and standard-memory VMs. | Not stated on pricing page | 2026-12-06 |
| [Grafana Cloud](https://freetierfinder.com/tool/grafana-cloud) | Hosted metrics, logs, traces and dashboards with 10k metric series, 50 GB of logs and 50 GB of traces a month. | No (stated on pricing page) | 2026-12-06 |
| [GrowthBook](https://freetierfinder.com/tool/growthbook) | Feature flags and A/B experimentation with unlimited flags, experiments and traffic for up to 3 users on GrowthBook Cloud. | No (stated on pricing page) | 2026-12-06 |
| [Healthchecks.io](https://freetierfinder.com/tool/healthchecks-io) | Cron job and scheduled task monitoring: alerts you when up to 20 jobs fail to check in on time, keeping the last 100 pings for each job. | Not stated on pricing page | 2026-12-06 |
| [Helicone](https://freetierfinder.com/tool/helicone) | LLM request logging, monitoring, sessions and a prompt playground for up to 10,000 requests a month. | Not stated on pricing page | 2026-12-06 |
| [Honeybadger](https://freetierfinder.com/tool/honeybadger) | Error tracking, logging and performance monitoring, 1 uptime monitor and 1 status page, with unlimited projects. | Not stated on pricing page | 2026-12-06 |
| [Honeycomb](https://freetierfinder.com/tool/honeycomb) | Distributed tracing, log analytics and metrics for up to 20 million events a month. | Not stated on pricing page | 2026-12-06 |
| [Hookdeck](https://freetierfinder.com/tool/hookdeck) | Event Gateway for inbound webhooks with queueing, retries, routing, filters and logs: 10,000 events a month, 3-day retention, 1 user. | No (stated on pricing page) | 2026-12-06 |
| [Hoppscotch](https://freetierfinder.com/tool/hoppscotch) | An open-source API client for REST, GraphQL and realtime APIs with collections, environments, pre-request scripts and tests, a collection runner and code snippets. | Not stated on pricing page | 2026-12-06 |
| [Hyperbrowser](https://freetierfinder.com/tool/hyperbrowser) | 5,000 credits for cloud browsers, sandboxes, web fetch/search and AI agents, enough for about 50 browser hours or 5,000 fetched pages at base rates. | Not stated on pricing page | 2026-12-06 |
| [Inngest](https://freetierfinder.com/tool/inngest) | Durable workflows, background jobs and AI agent orchestration with 50,000 executions and 500,000 events a month, 5 concurrent steps, 3 workers plus unlimited serverless workers, and 5 seats. | No (stated on pricing page) | 2026-12-06 |
| [Insomnia](https://freetierfinder.com/tool/insomnia) | API client for REST, gRPC, GraphQL, WebSocket, SSE and MCP: unlimited Git Sync projects for up to 3 users, unlimited cloud/local projects, Inso CLI, unlimited collection runs and environments, end-to-end encryption, 1,000 mock requests a month. | Not stated on pricing page | 2026-12-06 |
| [Jam](https://freetierfinder.com/tool/jam) | One-click bug reports with screen recordings and console/network logs, plus Jira and Linear integrations and MCP debugging. | Not stated on pricing page | 2026-12-06 |
| [Kaggle Notebooks](https://freetierfinder.com/tool/kaggle-notebooks) | Free Jupyter notebooks with an optional free NVIDIA Tesla P100 GPU or TPU v3-8, 12-hour sessions (9 hours on TPU) and 20 GB of auto-saved disk. | Not stated on pricing page | 2026-12-06 |
| [Kinde](https://freetierfinder.com/tool/kinde) | Email, SMS and social login, MFA, B2B organizations, your own custom domain, machine-to-machine apps and billing, for up to 10,500 monthly active users. | No (stated on pricing page) | 2026-12-06 |
| [Knock](https://freetierfinder.com/tool/knock) | Notification workflows (email, SMS, push, chat and in-app feeds) with up to 10,000 messages a month, 500 in-app guide recipients, 500 agent credits, unlimited workflows, channels and team members. | No (stated on pricing page) | 2026-12-06 |
| [Langfuse](https://freetierfinder.com/tool/langfuse) | All platform features with limits, 50k units a month, 2 users. | No (stated on pricing page) | 2026-12-06 |
| [LangSmith](https://freetierfinder.com/tool/langsmith) | Tracing, evaluation and prompt tools for LLM apps and agents, with up to 5k base traces a month for one user. | Not stated on pricing page | 2026-12-06 |
| [Lightning AI](https://freetierfinder.com/tool/lightning-ai) | Up to 30 credits to start, 1 free Studio with 4-hour restarts, 32-core CPU Studios, single GPUs up to 2 at a time, and 50 GB of persistent storage. | No (stated on pricing page) | 2026-12-06 |
| [LocalXpose](https://freetierfinder.com/tool/localxpose) | Expose a local web app over HTTPS on a unique subdomain: 2 active HTTP/HTTPS tunnels. | No (stated on pricing page) | 2026-12-06 |
| [Mintlify](https://freetierfinder.com/tool/mintlify) | Hosted documentation sites with a web editor, custom domain, authentication, an API playground and an MCP server, for up to 5 editors. | No (stated on pricing page) | 2026-12-06 |
| [Mux](https://freetierfinder.com/tool/mux) | Video hosting and streaming APIs with 100,000 delivery minutes and 100,000 Mux Robots (AI workflow) units a month, for up to 10 stored on-demand videos. | No (stated on pricing page) | 2026-12-06 |
| [New Relic](https://freetierfinder.com/tool/new-relic) | Full-stack observability (APM, logs, infrastructure and 50+ capabilities) with 100 GB of data ingest a month. | No credit card required | 2026-12-06 |
| [ngrok](https://freetierfinder.com/tool/ngrok) | Public URLs for local apps, webhooks and demos on an assigned dev domain: up to 3 endpoints, 1GB transfer and 20k HTTP/S requests from a one-time $5 credit. | Not stated on pricing page | 2026-12-06 |
| [Novu](https://freetierfinder.com/tool/novu) | Notification infrastructure with an in-app inbox component: 10,000 workflow runs a month across email, in-app, SMS, chat and push, up to 5 workflows, Dev and Prod environments, US or EU data residency. | No (stated on pricing page) | 2026-12-06 |
| [OneSignal](https://freetierfinder.com/tool/onesignal) | Access to all messaging channels, basic automation and analytics, OneSignal AI and MCP, basic personalization, 10,000 email sends a month, and up to 3 active Journeys. | Not stated on pricing page | 2026-12-06 |
| [Opik](https://freetierfinder.com/tool/opik) | Comet's hosted Opik for AI observability: agent tracing and analysis, test suites and assertions, the Agent Playground and an Ollie coding harness trial, with 25,000 spans a month for up to 10 team members. | Not stated on pricing page | 2026-12-06 |
| [Pinggy](https://freetierfinder.com/tool/pinggy) | Public URLs for localhost from a single command, with request inspection and replay. | Not stated on pricing page | 2026-12-06 |
| [Postman](https://freetierfinder.com/tool/postman) | Postman API platform with 50 AI credits a month. | Not stated on pricing page | 2026-12-06 |
| [Pusher Channels](https://freetierfinder.com/tool/pusher-channels) | Hosted realtime WebSocket channels (pub/sub) with up to 200,000 messages a day and 100 concurrent connections. | Not stated on pricing page | 2026-12-06 |
| [Pydantic Logfire](https://freetierfinder.com/tool/pydantic-logfire) | Observability for apps and AI agents: 10 million logs, spans or metrics a month across 3 projects, kept 30 days. | No (stated on pricing page) | 2026-12-06 |
| [Respan](https://freetierfinder.com/tool/respan) | Full-platform LLM tracing, logging and evals with 100k logs, 1k scores, 5 datasets, 2 evaluators and 5 prompts. | No (stated on pricing page) | 2026-12-06 |
| [Retool](https://freetierfinder.com/tool/retool) | Build internal apps and workflows on Retool cloud for up to 5 users, with 250 pooled AI credits a month for app building and AI Actions. | Not stated on pricing page | 2026-12-06 |
| [Rollbar](https://freetierfinder.com/tool/rollbar) | Error monitoring with a real-time feed and alerts, intelligent error grouping, stack traces and telemetry, and deploy and version tracking for unlimited users and projects. | Not stated on pricing page | 2026-12-06 |
| [Safeguard](https://freetierfinder.com/tool/safeguard) | 5 fix PRs a month, 100 components scanned a month, unlimited MCP tool calls, all scanners at view depth and at least 1 on-demand scan a month. The API includes 10,000 free deterministic calls a month. | No (stated on pricing page) | 2026-12-06 |
| [Sentry](https://freetierfinder.com/tool/sentry) | Error monitoring and tracing, email alerts, 10 custom dashboards and MCP access. | Not stated on pricing page | 2026-12-06 |
| [StackBlitz](https://freetierfinder.com/tool/stackblitz) | Open a Node.js, React or Vite project in your browser and it runs right there, no install. Personal includes unlimited public projects and public GitHub repositories. | Not stated on pricing page | 2026-12-06 |
| [Steel](https://freetierfinder.com/tool/steel) | Hosted browsers for AI agents and scraping with $30 of one-time credits (browser hours are $0.10 each), 10 sessions at once and up to 3 seats. | No (stated on pricing page) | 2026-12-06 |
| [Stytch](https://freetierfinder.com/tool/stytch) | Authentication and authorization (OAuth, SSO, sessions and RBAC), unlimited organizations, 5 SSO or SCIM connections and 1,000 machine-to-machine tokens, for up to 10,000 monthly active users and AI agents. | Not stated on pricing page | 2026-12-06 |
| [Svix](https://freetierfinder.com/tool/svix) | A hosted webhook service with an embeddable webhooks UI, up to 50,000 messages a month, 50 messages a second and 7-day payload retention. | No (stated on pricing page) | 2026-12-06 |
| [ToolJet](https://freetierfinder.com/tool/tooljet) | Build internal tools on ToolJet Cloud with 2 builders, up to 50 end users, up to 10 apps, 100 AI credits a month and community Slack support. | Not stated on pricing page | 2026-12-06 |
| [Trigger.dev](https://freetierfinder.com/tool/trigger-dev) | Background jobs and AI agent tasks in TypeScript with $5 of free compute credits a month, 20 concurrent runs, unlimited tasks, 10 schedules, Dev and Prod environments and 5 team members. | No (stated on pricing page) | 2026-12-06 |
| [Uptime Kuma](https://freetierfinder.com/tool/uptime-kuma) | Monitor HTTP(s), TCP, ping, DNS and more with notifications and status pages, from your own server. | Not stated on pricing page | 2026-12-06 |
| [UptimeRobot](https://freetierfinder.com/tool/uptimerobot) | 50 website, API, keyword, port, ping, DNS and SSL monitors checked every 5 minutes, with basic status pages. | No (stated on pricing page) | 2026-12-06 |
| [Warp](https://freetierfinder.com/tool/warp) | Warp's modern terminal and Agent CLI; use Warp's AI with purchased credits or bring your own inference. | Not stated on pricing page | 2026-11-16 |
| [WorkOS AuthKit](https://freetierfinder.com/tool/workos-authkit) | AuthKit user management with social login, MFA and RBAC, free for up to 1 million users. | Not stated on pricing page | 2026-12-06 |
| [zrok](https://freetierfinder.com/tool/zrok) | Open-source tunnels to share local websites, files and TCP/UDP services publicly or privately (built on OpenZiti by NetFoundry): 5 GB a day, 50 shares. | No (stated on pricing page) | 2026-12-06 |

### Email

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [beehiiv](https://freetierfinder.com/tool/beehiiv) | Up to 2,500 subscribers, 1 team seat, newsletter, website and podcast. | No (stated on pricing page) | 2026-12-06 |
| [Benchmark Email](https://freetierfinder.com/tool/benchmark-email) | Every Benchmark feature, with room for 500 contacts, 1,000 emails a month, 1 user, 1 domain, 2 API keys and 150 AI credits a month. | Not stated on pricing page | 2026-12-06 |
| [Brevo](https://freetierfinder.com/tool/brevo) | Up to 300 emails a day. | No (stated on pricing page) | 2026-12-06 |
| [Buttondown](https://freetierfinder.com/tool/buttondown) | Free for the first 100 subscribers, with a rich-text or Markdown editor and sending from a custom domain. | Not stated on pricing page | 2026-12-06 |
| [EmailOctopus](https://freetierfinder.com/tool/emailoctopus) | Newsletter and email marketing for up to 2,500 subscribers and 10,000 emails a month, with a drag and drop editor and templates. | No (stated on pricing page) | 2026-12-06 |
| [Kit (ConvertKit)](https://freetierfinder.com/tool/kit-convertkit) | Up to 10,000 subscribers, unlimited landing pages, forms and broadcasts. | No (stated on pricing page) | 2026-12-06 |
| [Loops](https://freetierfinder.com/tool/loops) | Email marketing and transactional sending for up to 1,000 subscribed contacts, with 4,000 total sends per rolling 30 days and every feature included. | No (stated on pricing page) | 2026-12-06 |
| [Mailchimp](https://freetierfinder.com/tool/mailchimp) | Email campaigns for up to 250 contacts, with up to 500 sends a month (no more than 250 a day), 1 seat and 1 audience. | Not stated on pricing page | 2026-12-06 |
| [MailerLite](https://freetierfinder.com/tool/mailerlite) | Up to 250 subscribers, 2,500 monthly emails and 2 user seats, with campaigns, automations, a website, a landing page and signup forms. | Not stated on pricing page | 2026-12-06 |
| [Mailgun](https://freetierfinder.com/tool/mailgun) | Transactional email API and SMTP relay with 100 emails a day, tracking, webhooks and 1 custom sending domain. | Not stated on pricing page | 2026-12-06 |
| [Mailjet](https://freetierfinder.com/tool/mailjet) | Email marketing and transactional sending with API, SMTP relay, webhooks, an email editor and forms, up to 6,000 emails a month. | No (stated on pricing page) | 2026-12-06 |
| [Mailtrap](https://freetierfinder.com/tool/mailtrap) | Transactional email through API or SMTP, plus webhooks and templates, for up to 4,000 emails a month from one domain. | No (stated on pricing page) | 2026-12-06 |
| [Omnisend](https://freetierfinder.com/tool/omnisend) | Send up to 500 emails a month to 250 contacts, with forms, automations, segmentation and 500 web push notifications. | No | 2026-12-06 |
| [Postmark](https://freetierfinder.com/tool/postmark) | 100 emails a month to test the integration. | No (stated on pricing page) | 2026-12-06 |
| [Proton Mail](https://freetierfinder.com/tool/proton-mail) | An end-to-end encrypted email address with Proton Calendar, 500 MB of mail storage, rising to 1 GB when you complete the Get started checklist. | Not stated on pricing page | 2026-11-06 |
| [Resend](https://freetierfinder.com/tool/resend) | 3,000 emails a month, 3 domains, ticket support. | Not stated on pricing page | 2026-12-06 |
| [Sender](https://freetierfinder.com/tool/sender) | Send up to 15,000 emails a month to 2,500 subscribers with the drag-and-drop builder, templates, popups and forms. | No | 2026-12-06 |
| [SendPulse](https://freetierfinder.com/tool/sendpulse) | Email up to 500 subscribers, up to 15,000 emails a month, with 3 sender addresses, 5 automated flows, A/B tests and landing pages. | No (stated on pricing page) | 2026-12-06 |
| [SMTP2GO](https://freetierfinder.com/tool/smtp2go) | Send up to 1,000 emails a month through SMTP or the API, with automatic DKIM/SPF, bounce and spam tracking and real-time reporting. | No (stated on pricing page) | 2026-12-06 |
| [Substack](https://freetierfinder.com/tool/substack) | Free publishing to any number of subscribers. | Not stated on pricing page | 2026-12-06 |
| [Tuta](https://freetierfinder.com/tool/tuta) | End-to-end encrypted email and calendar with 1 GB of storage, 1 calendar, 3 labels, web/mobile/desktop apps, 2FA and 25 MB attachments, with no tracking. | Not stated on pricing page | 2026-12-06 |
| [Zoho Campaigns](https://freetierfinder.com/tool/zoho-campaigns) | Email campaigns to up to 2,000 contacts, 6,000 emails a month, 5 users, templates with drag and drop, generative AI and basic reports. | No (stated on pricing page) | 2026-12-06 |
| [Zoho Mail](https://freetierfinder.com/tool/zoho-mail) | Ad-free email on your own domain for up to 5 users, with 5 GB of mail storage each. | No (stated on pricing page) | 2026-12-06 |

### Forms

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Fillout](https://freetierfinder.com/tool/fillout) | Form builder with unlimited forms and seats, payments, conditional logic and 1,000 responses a month. | Not stated on pricing page | 2026-12-06 |
| [Formbricks](https://freetierfinder.com/tool/formbricks) | Self-host Formbricks surveys on your own servers, with API and webhooks, under the AGPLv3 Community Edition, free forever. | Not stated on pricing page | 2026-12-06 |
| [Formspree](https://freetierfinder.com/tool/formspree) | Form backend for static sites: point a form at Formspree and get 50 submissions a month by email. | Not stated on pricing page | 2026-12-06 |
| [Google Forms](https://freetierfinder.com/tool/google-forms) | Create forms and surveys and analyze responses in real time, with 15 GB of storage per user on the Personal (Free) plan. | Not stated on pricing page | 2026-12-06 |
| [Jotform](https://freetierfinder.com/tool/jotform) | The free Starter plan: 5 forms, 100 submissions a month and 500 stored submissions, with templates, payment integrations and widgets. | Not stated on pricing page | 2026-12-06 |
| [Tally](https://freetierfinder.com/tool/tally) | Unlimited forms and submissions, payments, signatures and file uploads. | Not stated on pricing page | 2026-12-06 |
| [Typebot](https://freetierfinder.com/tool/typebot) | Build unlimited chat-style forms and chatbots with 200 chats a month, native integrations, webhooks, and custom JavaScript and CSS. | Not stated on pricing page | 2026-12-06 |
| [Web3Forms](https://freetierfinder.com/tool/web3forms) | A form backend for static sites: unlimited forms and domains, 250 submissions a month, spam protection, hCaptcha and a custom redirect page. | Not stated on pricing page | 2026-12-06 |
| [Zoho Forms](https://freetierfinder.com/tool/zoho-forms) | Build 3 online forms with unlimited views and 500 submissions a month, 200 MB of file storage, mobile apps and up to 10 payments through Stripe, PayPal and other gateways. | Not stated on pricing page | 2026-12-06 |

### Meetings

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Loom](https://freetierfinder.com/tool/loom) | 25 videos per person, 5-minute recordings, transcription in 50+ languages, up to 50 members. | Not stated on pricing page | 2026-12-06 |
| [MeetGeek](https://freetierfinder.com/tool/meetgeek) | 3 hours of transcription a month from Zoom, Google Meet and Teams, bot-free recording, uploads, AI summaries and AI chat across your meetings. | No | 2026-12-06 |
| [Notta](https://freetierfinder.com/tool/notta) | Transcription of web meetings with speaker identification, 120 minutes a month, 50 file uploads a month and 10 AI summaries a month for one seat. | No | 2026-12-06 |
| [Read.ai](https://freetierfinder.com/tool/read-ai) | 5 meeting transcripts a month with summaries, unlimited enterprise search, a personalized meeting coach, basic integrations and apps for Windows, macOS, Android and iOS. | No | 2026-12-06 |
| [Slack](https://freetierfinder.com/tool/slack) | 90 days of message history, up to 10 apps. | Not stated on pricing page | 2026-12-06 |
| [Tactiq](https://freetierfinder.com/tool/tactiq) | Live transcripts of Google Meet, Zoom and Microsoft Teams calls for 10 meetings a month, 5 AI credits a month, AI insights and transcript sharing and export. | No | 2026-12-06 |
| [Zoom](https://freetierfinder.com/tool/zoom) | Meetings up to 40 minutes with up to 100 participants, 3 meeting summaries, 20 in-meeting questions and local recording. | Not stated on pricing page | 2026-12-06 |

### Productivity

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [AFFiNE](https://freetierfinder.com/tool/affine) | An open-source docs and whiteboard workspace: unlimited local workspaces, plus cloud storage of 10 GB, up to 3 members per workspace and 7 days of version history. | Not stated on pricing page | 2026-12-06 |
| [Airtable](https://freetierfinder.com/tool/airtable) | Unlimited bases, 1,000 records per base, up to 5 editors, 500 AI credits per editor each month, 1 GB of attachments, 100 automation runs and Interface Designer. | Not stated on pricing page | 2026-12-06 |
| [Anytype](https://freetierfinder.com/tool/anytype) | A local-first notes and objects workspace with unlimited private channels, 10 shared channels and 100 MB of remote storage. | Not stated on pricing page | 2026-12-06 |
| [Asana](https://freetierfinder.com/tool/asana) | Unlimited tasks and projects with list, board and calendar views; unlimited storage (100 MB max per file). | Not stated on pricing page | 2026-12-06 |
| [Basecamp](https://freetierfinder.com/tool/basecamp) | One Basecamp project for personal use, free forever, with 1 GB of storage and up to 3 users. | Not stated on pricing page | 2026-12-06 |
| [Baserow](https://freetierfinder.com/tool/baserow) | An open-source Airtable-style database with 3,000 rows and 2GB of storage per workspace, 2,000 automation credits, and Grid, Form and Gallery views. | Not stated on pricing page | 2026-12-06 |
| [ClickUp](https://freetierfinder.com/tool/clickup) | Unlimited tasks and free-plan members, collaborative docs, Kanban boards and sprint management, with 60 MB of storage. | No (stated on pricing page) | 2026-12-06 |
| [Clockify](https://freetierfinder.com/tool/clockify) | Unlimited time tracking with a timer, timesheet, calendar, auto tracker, Pomodoro timer, idle detection, reports and the mobile and desktop apps, for a team of up to 5. | Not stated on pricing page | 2026-12-06 |
| [Confluence](https://freetierfinder.com/tool/confluence) | Pages, spaces, databases and templates for up to 10 users, with 3 active whiteboards per user, 50 automation steps a month and 2 GB of file storage. | Not stated on pricing page | 2026-11-05 |
| [Excalidraw](https://freetierfinder.com/tool/excalidraw) | The full editor with 1 infinite scene, unlimited collaborators, 10 generative AI requests a day and PNG/SVG export. | Not stated on pricing page | 2026-12-06 |
| [Fathom](https://freetierfinder.com/tool/fathom) | Unlimited meeting recordings and transcriptions, a bot-free (beta) or bot capture option, instant AI call summaries, and clips and search across calls. | Not stated on pricing page | 2026-12-06 |
| [Fireflies.ai](https://freetierfinder.com/tool/fireflies-ai) | Unlimited transcription in 100+ languages, real-time notes and live transcriptions, meeting search, limited AI summaries and 20 AI credits; works with Zoom, Google Meet and Teams. | Not stated on pricing page | 2026-12-06 |
| [Fyxer AI](https://freetierfinder.com/tool/fyxer-ai) | Daily dashboard briefing, weekly email briefing, a daily follow-up list and audio meeting notes, on 400 credits a month. | Not stated on pricing page | 2026-12-06 |
| [GitBook](https://freetierfinder.com/tool/gitbook) | Publish docs with the block editor, Git Sync with GitHub or GitLab, interactive API docs, an auto-generated MCP server, page view analytics and email support, for one person. | Not stated on pricing page | 2026-12-06 |
| [Granola](https://freetierfinder.com/tool/granola) | AI meeting notes, AI chat within and across meetings, shared folders, custom note templates and multi-language support. | Not stated on pricing page | 2026-12-06 |
| [HubSpot CRM](https://freetierfinder.com/tool/hubspot-crm) | Manage contacts and deal pipelines, import data, use the Breeze Assistant and a reporting dashboard, with no expiration date. | No | 2026-12-06 |
| [Jira](https://freetierfinder.com/tool/jira) | Unlimited goals, projects, tasks and forms; backlog, list, board, timeline, calendar and summary views; AI-driven reports and dashboards; 150 automation steps a month; and 2 GB of storage for up to 10 users. | No (stated on pricing page) | 2026-11-22 |
| [Linear](https://freetierfinder.com/tool/linear) | Unlimited members, 2 teams, 250 issues, Linear Agent. | Not stated on pricing page | 2026-12-06 |
| [Lucidchart](https://freetierfinder.com/tool/lucidchart) | Diagramming with 3 editable documents, 100 templates, basic data linking, presentation mode, commenting and Lucid AI. | No (stated on pricing page) | 2026-12-06 |
| [MeisterTask](https://freetierfinder.com/tool/meistertask) | Unlimited tasks and team members, up to 3 projects and 5 notes, 20 Meister AI credits, templates, import from Asana and Trello, and mobile and desktop apps. | Not stated on pricing page | 2026-12-06 |
| [Miro](https://freetierfinder.com/tool/miro) | 3 editable boards and 7,000+ templates. | Not stated on pricing page | 2026-12-06 |
| [monday.com](https://freetierfinder.com/tool/monday-com) | Organize projects on up to 3 boards and 3 Docs with 200+ templates and the mobile apps, for up to 2 people. | No | 2026-12-06 |
| [NocoDB](https://freetierfinder.com/tool/nocodb) | An open-source Airtable alternative with 3 editor and 10 commenter seats, 1,000 records, 1 GB storage, 100 automation runs and 1,000 API calls a month. | No (pricing page says no credit card required) | 2026-12-06 |
| [Notion](https://freetierfinder.com/tool/notion) | Personal workspace with forms, sites, Notion Calendar and a trial of Notion AI. | Not stated on pricing page | 2026-12-06 |
| [Nuclino](https://freetierfinder.com/tool/nuclino) | Real-time collaborative docs with list, board, table and graph views, up to 3 canvases (whiteboards), integrations, the API and web, desktop and mobile apps, for up to 50 items. | Not stated on pricing page | 2026-12-06 |
| [Obsidian](https://freetierfinder.com/tool/obsidian) | The full Obsidian app, free without limits and with no sign-up required; a commercial license is optional. | Not stated on pricing page | 2026-12-06 |
| [Otter.ai](https://freetierfinder.com/tool/otter-ai) | 300 transcription minutes a month, live transcription, 3 lifetime file imports. | Not stated on pricing page | 2026-12-06 |
| [Plane](https://freetierfinder.com/tool/plane) | Projects and work items with cycles, modules, five layouts, intake, estimates and project pages for up to 12 users. | Not stated on pricing page | 2026-12-06 |
| [Raycast](https://freetierfinder.com/tool/raycast) | All built-in extensions and public community extensions, for personal or organizational use. | Not stated on pricing page | 2026-12-06 |
| [Rill Browser](https://freetierfinder.com/tool/rill-browser) | The Rill AI browser, free while in beta. | Not stated on pricing page | 2026-12-06 |
| [tl;dv](https://freetierfinder.com/tool/tl-dv) | Unlimited recordings, viewers, storage and transcription in 100+ languages, plus email and calendar integrations and mobile apps; 10 meetings with AI notes and 10 Ask AI queries. | No (stated on pricing page) | 2026-12-06 |
| [Todoist](https://freetierfinder.com/tool/todoist) | 5 personal projects, Smart Quick Add, task reminders. | Not stated on pricing page | 2026-12-06 |
| [Trello](https://freetierfinder.com/tool/trello) | Up to 10 boards per Workspace, 10 collaborators, unlimited cards and Power-Ups, 10 MB per file. | Not stated on pricing page | 2026-12-06 |
| [Whimsical](https://freetierfinder.com/tool/whimsical) | Visual workspace for flowcharts, wireframes, mind maps and docs, with unlimited boards and free viewers. | Not stated on pricing page | 2026-12-06 |
| [Zoho CRM](https://freetierfinder.com/tool/zoho-crm) | Contact management, follow-up reminders, workflow automation, tasks, meetings and calls, custom email templates, standard reports, APIs and mobile apps for up to 3 users. | No (stated on pricing page) | 2026-12-06 |
| [Zoho Projects](https://freetierfinder.com/tool/zoho-projects) | 3 projects for up to 5 users, with subtasks, a whiteboard, 5 GB of storage, 50 workflow action runs a month, mobile apps and Google and Office 365 integrations. | Not stated on pricing page | 2026-12-06 |

### Scheduling

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Cal.com](https://freetierfinder.com/tool/cal-com) | 1 user, unlimited links, calendar connections and meetings, email and SMS notifications, 100+ app integrations, with no usage limits. | No (stated on pricing page) | 2026-12-06 |
| [Calendly](https://freetierfinder.com/tool/calendly) | One event type, one calendar connection, one-on-one scheduling, a customizable booking page and a browser extension. | Not stated on pricing page | 2026-12-06 |
| [Setmore](https://freetierfinder.com/tool/setmore) | Unlimited appointments for up to 4 users, a booking page, online payments, email reminders and confirmations, and iOS and Android apps. | Not stated on pricing page | 2026-12-06 |
| [SimplyBook.me](https://freetierfinder.com/tool/simplybook-me) | Up to 50 bookings a month for 1 provider, a booking website, a booking widget, the admin app and basic email reminders. | No (stated on pricing page) | 2026-12-06 |
| [YouCanBook.me](https://freetierfinder.com/tool/youcanbook-me) | One booking page checking one calendar (Google, Apple, Microsoft and more), custom confirmation emails and booking questions, Zoom, Teams and Meet links, and Stripe payments. | Not stated on pricing page | 2026-12-06 |
| [zcal](https://freetierfinder.com/tool/zcal) | Unlimited scheduling links and calendar accounts, meeting polls, group events, email reminders, Stripe payments, Zoom, Meet and Teams, and embedding on your site. | Not stated on pricing page | 2026-12-06 |
| [Zoho Bookings](https://freetierfinder.com/tool/zoho-bookings) | Booking links for one user with online meetings, email notifications and reminders, and two-way calendar sync with Zoho, Google and Microsoft 365/Outlook.com. | No (stated on pricing page) | 2026-12-06 |

### Security

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Bitwarden](https://freetierfinder.com/tool/bitwarden) | Unlimited storage of logins, notes, cards and identities, access on any device and a password generator; a free 2-person shared vault lets you share with one other person. | Not stated on pricing page | 2026-12-06 |
| [Doppler](https://freetierfinder.com/tool/doppler) | Secrets manager with the Doppler CLI for local development, integrations, service tokens, secret referencing, API and webhook access, and 5 config syncs. | Not stated on pricing page | 2026-12-06 |
| [GitGuardian](https://freetierfinder.com/tool/gitguardian) | Finds leaked API keys and other secrets in your code in real time. | Not stated on pricing page | 2026-12-06 |
| [Infisical](https://freetierfinder.com/tool/infisical) | Open-source secrets manager for apps, CI pipelines and teams: 5 identities, unlimited projects, 3 environments, 10 secret syncs, 100+ integrations, secret sharing, references, overrides and 2FA. | Not stated on pricing page | 2026-12-06 |
| [Logto](https://freetierfinder.com/tool/logto) | Authentication and user management for your app with up to 50,000 monthly active users, audit logs, account APIs and one machine-to-machine app. | No (stated on pricing page) | 2026-12-06 |
| [NordPass](https://freetierfinder.com/tool/nordpass) | Encrypted password storage with autosave and autofill, plus a 30-day trial of Premium. | Not stated on pricing page | 2026-12-06 |
| [Proton Pass](https://freetierfinder.com/tool/proton-pass) | Unlimited logins, notes and credit cards on unlimited devices, browser, mobile and desktop apps, a password generator, passkeys and 10 hide-my-email aliases. | No (stated on pricing page) | 2026-12-06 |
| [Proton VPN](https://freetierfinder.com/tool/proton-vpn) | A free VPN for 1 device at a time at medium speed, with servers in 10 countries. | No (stated on pricing page) | 2026-12-06 |
| [Socket](https://freetierfinder.com/tool/socket) | Scans npm, PyPI and other dependencies for malware and 70+ risk types, auto-blocks malicious packages, with AI risk analysis: 1 dev seat, 1,000 scans a month. | Not stated on pricing page | 2026-12-06 |
| [SuperTokens](https://freetierfinder.com/tool/supertokens) | Login and session management (email password, social login, passwordless) on SuperTokens Cloud free under 5K MAU, or self-hosted with no MAU limit. | Not stated on pricing page | 2026-11-13 |
| [Tailscale](https://freetierfinder.com/tool/tailscale) | A private WireGuard-based network between your devices and servers: unlimited user devices for up to 6 users, 3 ACL groups, 50 tagged resources and 1,000 minutes a month for ephemeral resources. | Not stated on pricing page | 2026-12-06 |

### Social

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Beacons](https://freetierfinder.com/tool/beacons) | A customizable link in bio, a daily-updating media kit, unlimited digital products, affiliate links, Instagram auto-DM, real-time analytics, 50 email sends a month and 30 daily AI credits. | Not stated on pricing page | 2026-12-06 |
| [Bitly](https://freetierfinder.com/tool/bitly) | 5 short links and 2 QR Codes a month, 2 custom landing pages, 3 custom back-halves a month and unlimited clicks and scans. | Not stated on pricing page | 2026-12-06 |
| [Buffer](https://freetierfinder.com/tool/buffer) | Up to 3 channels, 10 scheduled posts per channel, 100 ideas, AI Assistant, 1 user. | Not stated on pricing page | 2026-12-06 |
| [Dyno](https://freetierfinder.com/tool/dyno) | A Discord bot for your server with starboard, tickets and automod, plus 25 custom commands, 10 autoresponders, 3 active giveaways, 3 forms, 3 reaction role menus and 3 autoroles. | Not stated on pricing page | 2026-12-06 |
| [Linktree](https://freetierfinder.com/tool/linktree) | Unlimited basic links, email and phone sign-ups. | Not stated on pricing page | 2026-12-06 |
| [Metricool](https://freetierfinder.com/tool/metricool) | Schedule up to 20 posts a month for one brand, analyze 5 competitors and see 30 days of analytics, with the AI assistant. | Not stated on pricing page | 2026-12-06 |
| [Publer](https://freetierfinder.com/tool/publer) | Schedule posts to 3 social accounts, with up to 10 scheduled posts per account at a time, 25 saved drafts, the Linkie link-in-bio page and free trials of most paid features. | Not stated on pricing page | 2026-12-06 |
| [Zoho Social](https://freetierfinder.com/tool/zoho-social) | Publish and schedule to 6 channels for one brand (X, Instagram, a Facebook Page, a LinkedIn profile and company page, and a Google Business Profile), with 5 AI credits and 24/5 email support. | No (stated on pricing page) | 2026-12-06 |
| [Zulip](https://freetierfinder.com/tool/zulip) | Hosted team chat with topic threading, hundreds of integrations, guest accounts, advanced roles and 5 GB of file storage, with 10,000 messages of search history. | Not stated on pricing page | 2026-12-06 |

### Storage

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Backblaze B2](https://freetierfinder.com/tool/backblaze-b2) | S3-compatible, always-hot object storage with the first 10 GB always free, free Class A, B and C API calls, and free egress up to 3 times your average monthly storage. | Not stated on pricing page | 2026-12-06 |
| [Box](https://freetierfinder.com/tool/box) | 10 GB of storage for one user with shared folders and links, 2-factor authentication, Microsoft 365 and Google Workspace integrations, and 5 Box Sign e-signature requests a month. | Not stated on pricing page | 2026-12-06 |
| [Cloudflare R2](https://freetierfinder.com/tool/cloudflare-r2) | 10 GB-month of storage, 1 million Class A (write) and 10 million Class B (read) operations a month, with no egress fees. | Not stated on pricing page | 2026-12-06 |
| [Cloudinary](https://freetierfinder.com/tool/cloudinary) | Image and video APIs with upload, transformations, video streaming and CDN delivery on 25 monthly credits. | No (stated on pricing page) | 2026-12-06 |
| [Dropbox](https://freetierfinder.com/tool/dropbox) | 2 GB to store and share files. | Not stated on pricing page | 2026-12-06 |
| [GalleryDock](https://freetierfinder.com/tool/gallerydock) | Free-forever client galleries at 0 EUR a month: 3 galleries, 1 GB storage, photos and videos, password protection, your logo as a watermark, favorites, download on/off, embedding, and a shop for digital and print sales. | No (stated on pricing page) | 2026-12-06 |
| [Google Drive](https://freetierfinder.com/tool/google-drive) | Up to 15 GB of storage shared across Google services. | Not stated on pricing page | 2026-12-06 |
| [ImageKit](https://freetierfinder.com/tool/imagekit) | Image and video CDN with real-time optimization and transformation plus a media library. | Not stated on pricing page | 2026-12-06 |
| [Mega](https://freetierfinder.com/tool/mega) | Free plan with 20 GB storage and limited transfer for 1 user. | Not stated on pricing page | 2026-12-06 |
| [Proton Drive](https://freetierfinder.com/tool/proton-drive) | 5 GB of end-to-end encrypted storage for files, photos and documents, with an online document and spreadsheet editor. | Not stated on pricing page | 2026-12-06 |
| [Tigris](https://freetierfinder.com/tool/tigris) | 5 GB of globally distributed, S3-compatible object storage every month, plus 10,000 write/list requests and 100,000 read requests, with no egress fees. | No (stated on pricing page) | 2026-12-06 |
| [Uploadcare](https://freetierfinder.com/tool/uploadcare) | File uploader widget, upload API, basic image transformations and CDN delivery. | Not stated on pricing page | 2026-12-06 |
| [UploadThing](https://freetierfinder.com/tool/uploadthing) | Type-safe file uploads for web apps (an upload button plus server routes) with 2 GB of storage and unlimited uploads and downloads. | Not stated on pricing page | 2026-12-06 |

### Video

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [CapCut](https://freetierfinder.com/tool/capcut) | Online and desktop photo and video editor with AI tools. | No (stated on pricing page) | 2026-12-06 |
| [Clipchamp](https://freetierfinder.com/tool/clipchamp) | Free video editor with AI editing, recorders, free stock assets and filters. | No (stated on pricing page) | 2026-12-06 |
| [DaVinci Resolve](https://freetierfinder.com/tool/davinci-resolve) | The free version of DaVinci Resolve for editing, color, visual effects and audio, with multi-user collaboration and HDR grading. | Not stated on pricing page | 2026-12-06 |
| [Descript](https://freetierfinder.com/tool/descript) | 60 media minutes a month with transcription in 25 languages and text-based editing. | Not stated on pricing page | 2026-12-06 |
| [Kapwing](https://freetierfinder.com/tool/kapwing) | 10 credits, unlimited exports up to 4 minutes at 720p, 5 GB storage. | Not stated on pricing page | 2026-12-06 |
| [OBS Studio](https://freetierfinder.com/tool/obs-studio) | Free, open-source recording and live streaming: unlimited scenes built from window captures, images, text, browser windows, webcams and capture cards, an audio mixer with per-source filters, Studio Mode, hotkeys and plugins. | No (free software, no account needed) | 2026-12-06 |
| [Streamlabs](https://freetierfinder.com/tool/streamlabs) | Go live from your PC, laptop or phone with hundreds of free overlays and widget themes, alert and chat widgets, a tip page with no Streamlabs fees, Cloudbot chat moderation, Dual Output (one vertical, one horizontal), 5 stream automations, 100 Sidekick interactions and 1GB of cloud storage. | Not stated on pricing page | 2026-12-06 |
| [Wistia](https://freetierfinder.com/tool/wistia) | Host and share videos with an ad-free player, 25 GB of storage, the recording studio and AI editing, and 3,000+ lifetime credits. | No (stated on pricing page) | 2026-12-06 |

### Websites

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Carrd](https://freetierfinder.com/tool/carrd) | Build up to three one-page sites per account with all of Carrd's core features. | Not stated on pricing page | 2026-12-06 |
| [Contentful](https://freetierfinder.com/tool/contentful) | Headless CMS for structured content with 10 users, 2 locales, 2 environments and up to 10,000 records. | Not stated on pricing page | 2026-12-06 |
| [Contentstack](https://freetierfinder.com/tool/contentstack) | One project with the headless CMS, Visual Editor, Brand Kit, Agent OS and Launch front-end hosting, for 3 users, with 100K API calls and 100 GB of bandwidth a month. | No (stated on pricing page) | 2026-12-06 |
| [DatoCMS](https://freetierfinder.com/tool/datocms) | A free-forever headless CMS project with 2 editors, 300 records, 10 GB of traffic and 100k API calls a month. | No (stated on pricing page) | 2026-12-06 |
| [Durable](https://freetierfinder.com/tool/durable) | Generate a small-business website with AI and publish it on a free durable.site subdomain, with SEO, hosting, unlimited traffic, 300 AI credits to try and a CRM for up to 10 customers. | Not stated on pricing page | 2026-12-06 |
| [Framer](https://freetierfinder.com/tool/framer) | A Framer domain, 5 GB bandwidth, design pages, an MCP server, 1 automation and 500 AI credits to try Agents. | Not stated on pricing page | 2026-12-06 |
| [Hashnode](https://freetierfinder.com/tool/hashnode) | A developer blog on a hashnode.dev address: unlimited Markdown posts, comments, series and analytics, with an editor that is agent-ready. | Not stated on pricing page | 2026-12-06 |
| [Hygraph](https://freetierfinder.com/tool/hygraph) | GraphQL headless CMS with unlimited asset storage, live preview, commenting and assignment workflow, 1 environment and 5 webhooks. | Not stated on pricing page | 2026-10-30 |
| [Prismic](https://freetierfinder.com/tool/prismic) | A headless CMS with the Visual Page Builder, unlimited documents, types and assets, image optimization and the Migration API. | Not stated on pricing page | 2026-12-06 |
| [Sanity](https://freetierfinder.com/tool/sanity) | Headless CMS with a hosted content database, live preview and up to 20 seats. | Not stated on pricing page | 2026-12-06 |
| [SITE123](https://freetierfinder.com/tool/site123) | A free website on a SITE123 subdomain with 250 MB of storage and 250 MB of bandwidth, free to use indefinitely. | No (stated on pricing page) | 2026-12-06 |
| [Softr](https://freetierfinder.com/tool/softr) | No-code business apps, client portals, databases, forms and workflows, with up to 3 builders and 5 app users. | Not stated on pricing page | 2026-12-06 |
| [Storyblok](https://freetierfinder.com/tool/storyblok) | Visual headless CMS with 100k API requests, 100 GB of traffic and 25k AI credits. | Not stated on pricing page | 2026-12-06 |
| [Strikingly](https://freetierfinder.com/tool/strikingly) | Unlimited free sites on a strikingly.com address, each with 500 MB of storage and 5 GB of bandwidth a month, and one product for sale. | Not stated on pricing page | 2026-12-06 |
| [Webflow](https://freetierfinder.com/tool/webflow) | Webflow.io domain, 2 static pages, limited CMS, 1 GB bandwidth, 50 form submissions. | Not stated on pricing page | 2026-12-06 |
| [Wix](https://freetierfinder.com/tool/wix) | Build a site for free. | No (stated on pricing page) | 2026-12-06 |

### Writing

| Tool | Free tier | Card required | Checked |
| --- | --- | --- | --- |
| [Grammarly](https://freetierfinder.com/tool/grammarly) | Spelling and grammar checks, tone detection, 100 AI prompts. | Not stated on pricing page | 2026-12-06 |
| [LanguageTool](https://freetierfinder.com/tool/languagetool) | Grammar, spelling and punctuation checks in 30+ languages, up to 2,000 characters per text field, and 3 AI sentence rephrasings a day. | Not stated on pricing page | 2026-12-06 |
| [ProWritingAid](https://freetierfinder.com/tool/prowritingaid) | Grammar, spelling and punctuation checks, the word explorer and thesaurus, 40+ document types, 10 rephrases, 3 Sparks and 3 Creative Nudges a day, and 2 runs of each line editing report a day. | Not stated on pricing page | 2026-12-06 |
| [QuillBot](https://freetierfinder.com/tool/quillbot) | Paraphrase up to 125 words in 2 modes (Standard and Fluency), basic grammar fixes, humanize up to 125 words with limited usage, summaries up to 1,200 words, limited AI Detector and AI chat. | Not stated on pricing page | 2026-12-06 |
| [Rytr](https://freetierfinder.com/tool/rytr) | 1 connected source, 25 active relationships, 25 Engage actions a month, 3 person research runs and a daily briefing. | Not stated on pricing page | 2026-12-06 |
| [Typst](https://freetierfinder.com/tool/typst) | Online editor for the Typst typesetting language: create, share and collaborate on projects, community packages and templates, conversion from LaTeX, Word and Markdown, 200MB storage. The Typst compiler itself is open source and free to run locally. | Not stated on pricing page | 2026-12-06 |
| [Wordtune](https://freetierfinder.com/tool/wordtune) | Unlimited spelling and grammar checks, 10 rewrites and AI suggestions a day, and 3 AI summaries a month. | Not stated on pricing page | 2026-12-06 |

### Promos and startup credits

| Offer | Type | Expires | Checked |
| --- | --- | --- | --- |
| [Adobe Creative Cloud: Cyber Monday: about 57% off Creative Cloud Pro for the first year](https://freetierfinder.com/promo/adobe-creative-cloud) | Black Friday deal | Dec 6, 2026 | 2026-12-06 |
| [Adobe Firefly: Cyber Monday: up to 60% off Firefly Pro and Pro Plus for 6 months](https://freetierfinder.com/promo/adobe-firefly) | Black Friday deal | Dec 6, 2026 | 2026-12-06 |
| [Akamai Cloud (Linode): $100 credit for 60 days for new customers](https://freetierfinder.com/promo/akamai-cloud-linode) | One-time credits | No end date stated | 2026-11-22 |
| [Algolia Startup Program: $10,000 in Algolia credits, valid for 12 months](https://freetierfinder.com/promo/algolia-startup-program) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Amplitude Startup Plan: First year 100% free on the Growth plan, up to 100M events a month](https://freetierfinder.com/promo/amplitude-startup-plan) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Atlassian for Startups: Atlassian Cloud Premium free for 12 months, up to 50 users](https://freetierfinder.com/promo/atlassian-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Auth0 for Startups: One year of Auth0 free with B2B Professional features and 100k MAUs](https://freetierfinder.com/promo/auth0-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [AWS Activate: Up to $200,000 in credits; the Founders tier is up to $5,000](https://freetierfinder.com/promo/aws-activate) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [AWS Free Tier: Up to $200 in AWS credits for new accounts](https://freetierfinder.com/promo/aws-free-tier) | One-time credits | Credits usable up to 6 months after account creation | 2026-11-21 |
| [Azure for Students: $100 Azure credit for 12 months, no credit card](https://freetierfinder.com/promo/azure-for-students) | Student offer | No end date stated | 2026-11-21 |
| [beehiiv: 20% off any annual plan with code BFCM2026](https://freetierfinder.com/promo/beehiiv) | Black Friday deal | Limited time; no end date stated | 2026-12-06 |
| [BoltAI: Up to 40% off perpetual licenses with code BFCM2026](https://freetierfinder.com/promo/boltai) | Black Friday deal | Dec 1, 2026 | 2026-11-30 |
| [Brevo: 30% off the first year of annual Starter or Standard with code BREVOFRIDAY2026](https://freetierfinder.com/promo/brevo) | Black Friday deal | Nov 30, 2026, 11:59 PM CET (2026-11-30 22:59 UTC) | 2026-11-30 |
| [Cartesia Startups Grant: 12 months of Cartesia's Scale plan free, then $299 a month unless you cancel](https://freetierfinder.com/promo/cartesia-startups-grant) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Cerebras: $5 in free inference credit to start](https://freetierfinder.com/promo/cerebras) | One-time credits | Credit expires 30 days after activation | 2026-11-21 |
| [CleanShot X: Up to 50% off Basic one-time or Pro first year](https://freetierfinder.com/promo/cleanshot-x) | Black Friday deal | Ended (checked 2026-12-03 00:00 UTC) | 2026-12-03 |
| [Clipstral: Clipstral open-weight multimodal embeddings under Apache 2.0](https://freetierfinder.com/promo/clipstral) | New free tier | No end date stated | 2026-12-04 |
| [Cloudflare for Startups: Up to $350,000 in credits; the entry tier is $10,000](https://freetierfinder.com/promo/cloudflare-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Cloudflare Workers AI: 10,000 Neurons a day of AI inference](https://freetierfinder.com/promo/cloudflare-workers-ai) | Generous free tier | Ongoing | 2026-11-21 |
| [Cloudways: 80% off hosting for the first 2 months with code BFCM802](https://freetierfinder.com/promo/cloudways) | Black Friday deal | Limited time; no end date stated | 2026-12-06 |
| [Coderblock: 50% off your first payment on Pro or Business, and one credit pack](https://freetierfinder.com/promo/coderblock) | Black Friday deal | 2026-12-01 08:00 UTC | 2026-11-30 |
| [Colossyan: 40% off the first year of Professional with code BLACKFRIDAY40](https://freetierfinder.com/promo/colossyan) | Black Friday deal | Nov 30, 2026, 11:59 PM PT (2026-12-01 08:00 UTC) | 2026-11-30 |
| [Craft: 40% off yearly Craft Plus and Family with code BLACKFRIDAY26-A](https://freetierfinder.com/promo/craft) | Black Friday deal | Limited time; no end date stated | 2026-12-06 |
| [Datadog for Startups: A year of Datadog, up to $100,000 in credits](https://freetierfinder.com/promo/datadog-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Deepgram: $200 in free speech API credit](https://freetierfinder.com/promo/deepgram) | One-time credits | No end date stated | 2026-11-21 |
| [Descript: Cyber Monday: bonus AI credits on annual Creator and Business (today only)](https://freetierfinder.com/promo/descript) | Black Friday deal | Nov 30, 2026, 11:59 PM PT (2026-12-01 07:59 UTC) | 2026-11-30 |
| [DevWorkspace Pro: 40% off Monthly, Yearly and Lifetime plans](https://freetierfinder.com/promo/devworkspace-pro) | Black Friday deal | Dec 9, 2026, 23:00 UTC (2026-12-09 23:00 UTC) | 2026-12-06 |
| [E2B for Startups: One-time $20,000 in E2B credits plus the Pro tier](https://freetierfinder.com/promo/e2b-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Elementor: Cyber Monday: up to 30% off 1-year plans](https://freetierfinder.com/promo/elementor) | Black Friday deal | Dec 1, 2026, 11:59 PM EST (2026-12-02 04:59 UTC) | 2026-11-30 |
| [ElevenLabs: 10,000 free voice credits every month](https://freetierfinder.com/promo/elevenlabs) | Generous free tier | Ongoing | 2026-11-21 |
| [ElevenLabs: Creator annual $99 and Pro annual $445.50 for the first year (55% off)](https://freetierfinder.com/promo/elevenlabs) | Black Friday deal | Dec 1, 2026, 11:59 PM ET (2026-12-02 04:59 UTC) | 2026-11-30 |
| [ElevenLabs Startup Grants: 33,000,000 characters (ElevenLabs says "$5,500+ in value", about 680 hours of Agents)](https://freetierfinder.com/promo/elevenlabs-startup-grants) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Figma for Education: Free Figma Professional tier for students and educators](https://freetierfinder.com/promo/figma-for-education) | Student offer | No end date stated | 2026-11-21 |
| [Fin Startup Pack (Intercom): $500,000+ in credits and perks, including a free year of Intercom and Fin](https://freetierfinder.com/promo/fin-startup-pack-intercom) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Fish Audio: 50% off your first year of annual plans](https://freetierfinder.com/promo/fish-audio) | Black Friday deal | Dec 4, 2026, 11:59 PM PT (2026-12-05 07:59 UTC) | 2026-12-03 |
| [Fliki: 50% off annual Standard and Premium plans with FLIKIBFCM50](https://freetierfinder.com/promo/fliki) | Black Friday deal | Dec 2, 2026, 00:00 UTC (2026-12-02 00:00 UTC) | 2026-11-30 |
| [Framer: 50% off the first year of Pro, plus 2,000 Agent credits](https://freetierfinder.com/promo/framer) | Black Friday deal | Dec 1, 2026, 09:00 CET (2026-12-01 08:00 UTC) | 2026-11-30 |
| [getimg.ai: 40% off your first payment](https://freetierfinder.com/promo/getimg-ai) | Black Friday deal | 2026-12-02 11:59 UTC | 2026-11-30 |
| [GetResponse: Up to 40% off monthly, yearly or 2-year plans](https://freetierfinder.com/promo/getresponse) | Black Friday deal | Dec 3, 2026, 22:59 UTC (2026-12-03 22:59 UTC) | 2026-11-30 |
| [GitHub Copilot Student: Free Copilot Student plan for verified students](https://freetierfinder.com/promo/github-copilot-student) | Student offer | No end date stated | 2026-11-21 |
| [GitHub for Startups: $10,000 in GitHub credits for up to 12 months](https://freetierfinder.com/promo/github-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [GitHub Student Developer Pack: Free GitHub Pro plus partner offers for verified students](https://freetierfinder.com/promo/github-student-developer-pack) | Student offer | No end date stated | 2026-11-21 |
| [GitLab for Startups: Free GitLab Ultimate for one year, up to 20 seats, for seed-stage startups](https://freetierfinder.com/promo/gitlab-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Google AI Pro: Free student plan for 1 year](https://freetierfinder.com/promo/google-ai-pro) | Student offer | Redeem by Dec 31, 2026 | 2026-12-06 |
| [Google Cloud: $300 in free credit for 90 days](https://freetierfinder.com/promo/google-cloud) | One-time credits | No end date stated | 2026-11-21 |
| [Google for Startups Cloud: Up to $350,000 in Cloud credits for Pre-Seed to Series A startups](https://freetierfinder.com/promo/google-for-startups-cloud) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Google Vids: Free AI video generation for any Google account](https://freetierfinder.com/promo/google-vids) | New free tier | No end date stated | 2026-11-21 |
| [Grammarly: 50% off Grammarly Pro for the first subscription period](https://freetierfinder.com/promo/grammarly) | Black Friday deal | Limited time; no end date stated | 2026-12-06 |
| [Grok: Grok Premium: pay for 1 month, get 1 free ($30 for 2 months)](https://freetierfinder.com/promo/grok) | Black Friday deal | Dec 2, 2026, 12:00 AM PT (2026-12-02 08:00 UTC) | 2026-11-30 |
| [Grok for Startups (xAI): Credits across Grok, Grok Build, Grok Bot and the Grok API](https://freetierfinder.com/promo/grok-for-startups-xai) | Startup credits | Ongoing program; terms can change | 2026-11-22 |
| [HeyGen: Voice Turbo text-to-speech API free for a limited time](https://freetierfinder.com/promo/heygen) | Limited-time free model | Limited time; no end date stated | 2026-11-28 |
| [Hiro Stacks API: Free Stacks Blockchain API from October 30, with paid plans retired](https://freetierfinder.com/promo/hiro-stacks-api) | New free tier | Ongoing from Oct 30, 2026 | 2026-11-21 |
| [Hostinger: Up to 85% off 48-month web hosting plans](https://freetierfinder.com/promo/hostinger) | Black Friday deal | Dec 14, 2026 | 2026-12-06 |
| [HubSpot for Startups: 30% to 90% off HubSpot in year one](https://freetierfinder.com/promo/hubspot-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Hyper3D Rodin: At least 50% off the first term of Creator and Business plans](https://freetierfinder.com/promo/hyper3d-rodin) | Black Friday deal | Dec 8, 2026, 23:59 UTC (2026-12-08 23:59 UTC) | 2026-12-06 |
| [Incogni: 58% off annual plans with code BFCM26](https://freetierfinder.com/promo/incogni) | Black Friday deal | Dec 5, 2026, 8:00 AM UTC (2026-12-05 08:00 UTC) | 2026-12-03 |
| [InVideo AI: Up to 60% off annual per-seat plans](https://freetierfinder.com/promo/invideo-ai) | Black Friday deal | 2026-12-01 08:00 UTC | 2026-11-30 |
| [JetBrains: 40% off new annual IDE subscriptions with code BF2026](https://freetierfinder.com/promo/jetbrains) | Black Friday deal | Dec 2, 2026 | 2026-11-30 |
| [JetBrains Student Pack: Free JetBrains IDEs for the duration of your studies](https://freetierfinder.com/promo/jetbrains-student-pack) | Student offer | No end date stated | 2026-11-21 |
| [Kinsta: 50% off monthly for 3 months, or 3 months off annual](https://freetierfinder.com/promo/kinsta) | Black Friday deal | Dec 2, 2026 | 2026-11-30 |
| [Kit (ConvertKit): A free newsletter plan for up to 10,000 subscribers](https://freetierfinder.com/promo/kit-convertkit) | Generous free tier | Ongoing | 2026-12-03 |
| [Kittl: 50% off the first year of Max](https://freetierfinder.com/promo/kittl) | Black Friday deal | 2026-12-01 05:00 UTC | 2026-11-30 |
| [Kling AI: 50% off the first year of annual plans, 35% off 3 months of monthly](https://freetierfinder.com/promo/kling-ai) | Black Friday deal | Dec 3, 2026, 16:00 Beijing time (2026-12-03 08:00 UTC) | 2026-11-30 |
| [KRAFTON Raon-1 mini: Raon-1 mini preview API free for a limited time](https://freetierfinder.com/promo/krafton-raon-1-mini) | Limited-time free model | Limited time; no end date stated | 2026-11-21 |
| [Krea: Up to 70% off yearly plans and Seedance 2.5 up to 75% off](https://freetierfinder.com/promo/krea) | Black Friday deal | Dec 2, 2026, 11:59 PM PT (2026-12-03 08:00 UTC) | 2026-11-30 |
| [LG K-EXAONE 2.5: K-EXAONE 2.5 API free for anyone with an API key](https://freetierfinder.com/promo/lg-k-exaone-2-5) | New free tier | No end date stated | 2026-11-28 |
| [Magnific: Up to 62% off annual plans, plus gift credits](https://freetierfinder.com/promo/magnific) | Black Friday deal | Dec 1, 2026, 08:00 CET (2026-12-01 07:00 UTC) | 2026-11-30 |
| [MailerLite: 26% off annual Comfort or Power plans with LITEFRIDAY26](https://freetierfinder.com/promo/mailerlite) | Black Friday deal | Dec 18, 2026, 16:00 UTC (2026-12-18 16:00 UTC) | 2026-12-06 |
| [Meshy: Up to 50% off yearly plans plus 2 extra months for Free-plan users](https://freetierfinder.com/promo/meshy) | Black Friday deal | Dec 2, 2026 | 2026-11-30 |
| [Microsoft Azure: $200 credit for 30 days with an Azure free account](https://freetierfinder.com/promo/microsoft-azure) | One-time credits | No end date stated | 2026-11-21 |
| [Microsoft for Startups: Up to $150,000 in Startup credits, plus AI tools and technical resources](https://freetierfinder.com/promo/microsoft-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-22 |
| [Mixpanel for Startups: First year free on the Startup Plan, worth $145,000](https://freetierfinder.com/promo/mixpanel-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Modal for Startups: Free GPU credits for VC-backed startups](https://freetierfinder.com/promo/modal-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [MongoDB for Startups: Atlas credits; up to $15K through the Fin Startup Pack](https://freetierfinder.com/promo/mongodb-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Moosend: 50% off the first year of annual Pro with code BFCM50](https://freetierfinder.com/promo/moosend) | Black Friday deal | Dec 1, 2026 | 2026-11-30 |
| [Mubert: Cyber Monday: up to 50% off annual plans for the first year](https://freetierfinder.com/promo/mubert) | Black Friday deal | Nov 30, 2026, 11:59 PM PT (2026-12-01 08:00 UTC) | 2026-11-30 |
| [Neon (Databricks Startup Program): Up to $200K in Neon and Databricks credits; self-funded startups get up to $1,000](https://freetierfinder.com/promo/neon-databricks-startup-program) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Nexconn Chat: Full Chat Pro free up to 10,000 monthly users, kept free through 2027](https://freetierfinder.com/promo/nexconn-chat) | New free tier | Send a first message by Dec 31, 2026 | 2026-12-06 |
| [NordPass: Up to 58% off annual Personal plans plus 3 extra months](https://freetierfinder.com/promo/nordpass) | Black Friday deal | Dec 9, 2026 | 2026-12-06 |
| [Notion for Startups: Business plan with Notion AI free for up to 6 months](https://freetierfinder.com/promo/notion-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Olmicro: Olmicro: five fully open base models from 275M to 2.7B](https://freetierfinder.com/promo/olmicro) | New free tier | No end date stated | 2026-12-04 |
| [Omnisend: 30% off your first 3 months with code BLACK-FRIDAY-2026](https://freetierfinder.com/promo/omnisend) | Black Friday deal | Dec 1, 2026 | 2026-11-30 |
| [OpenArt: Cyber Monday: up to 40% off annual plans and up to 50% off video models](https://freetierfinder.com/promo/openart) | Black Friday deal | 2026-12-01 07:59 UTC | 2026-11-30 |
| [OpenCode: Free models on OpenCode Console](https://freetierfinder.com/promo/opencode) | Limited-time free models | Limited time; no end date stated | 2026-12-03 |
| [OpenRouter: ScaleDown Toolcall free on OpenRouter and Vercel AI Gateway](https://freetierfinder.com/promo/openrouter) | Limited-time free model | No end date stated | 2026-12-03 |
| [OpenRouter: Baidu ERNIE 5.5 Flash Preview free on OpenRouter](https://freetierfinder.com/promo/openrouter) | Limited-time free model | No end date stated | 2026-11-28 |
| [OpenRouter: Particle AI Particle-1 coding model free on OpenRouter](https://freetierfinder.com/promo/openrouter) | Limited-time free model | No end date stated | 2026-11-28 |
| [OpenRouter: Recursive Flint 1.1 free on OpenRouter and Vercel AI Gateway](https://freetierfinder.com/promo/openrouter) | Limited-time free model | No end date stated | 2026-12-03 |
| [Oracle Cloud Infrastructure: US$300 cloud credit for 30 days, then Always Free services](https://freetierfinder.com/promo/oracle-cloud-infrastructure) | One-time credits | No end date stated | 2026-11-21 |
| [Otter.ai: Cyber Monday: 50% off Pro annual or Business annual](https://freetierfinder.com/promo/otter-ai) | Black Friday deal | Limited time; no end date stated | 2026-12-06 |
| [OVHcloud Startup Program: Up to $12,000 in free cloud credits at START level; up to $120,000 at SCALE level](https://freetierfinder.com/promo/ovhcloud-startup-program) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Pictory: Cyber Monday: Starter from $12.50 a month billed annually (was $29)](https://freetierfinder.com/promo/pictory) | Black Friday deal | Dec 2, 2026, 8:00 AM UTC (2026-12-02 08:00 UTC) | 2026-11-30 |
| [Pika: Up to 60% off the first year of annual plans](https://freetierfinder.com/promo/pika) | Black Friday deal | Dec 2, 2026, 11:59 PM PST (2026-12-03 07:59 UTC) | 2026-11-30 |
| [PixVerse: Up to 59% off annual plans plus Black Friday bonus credits](https://freetierfinder.com/promo/pixverse) | Black Friday deal | 2026-12-01 08:00 UTC | 2026-11-30 |
| [PostHog for Startups: $50,000 in PostHog credits for 12 months, plus $12,000 in partner perks](https://freetierfinder.com/promo/posthog-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Proton: Proton Unlimited 23% off, $9.99 a month on a 12-month plan](https://freetierfinder.com/promo/proton) | Black Friday deal | Ended (checked 2026-12-03 00:00 UTC) | 2026-12-03 |
| [ProWritingAid: 50% off Premium and Premium Pro, yearly and lifetime (Cyber Monday)](https://freetierfinder.com/promo/prowritingaid) | Black Friday deal | Dec 1, 2026, 2:59 AM EST (2026-12-01 07:59 UTC) | 2026-11-30 |
| [Proxyman: 30% off perpetual licenses with code BF2026](https://freetierfinder.com/promo/proxyman) | Black Friday deal | Ended (checked 2026-12-03 00:00 UTC) | 2026-12-03 |
| [Publer: 40% off all paid plans through the Black Friday Quest](https://freetierfinder.com/promo/publer) | Black Friday deal | Ended (checked 2026-12-03 00:00 UTC) | 2026-12-03 |
| [QuillBot: 40% off Premium through December 6](https://freetierfinder.com/promo/quillbot) | Black Friday deal | Dec 6, 2026 | 2026-12-06 |
| [Qwen4-35B-A3B: Qwen4-35B-A3B open weights under Apache 2.0, with a 1M-token context](https://freetierfinder.com/promo/qwen4-35b-a3b) | New free tier | No end date stated | 2026-12-04 |
| [Raycast: 30% off Pro and Teams Pro, 15% off Pro+ for new annual subscribers](https://freetierfinder.com/promo/raycast) | Black Friday deal | Dec 1, 2026, 23:59 UTC (2026-12-01 23:59 UTC) | 2026-11-30 |
| [Recraft: 40% off any yearly plan, from $6 a month](https://freetierfinder.com/promo/recraft) | Black Friday deal | Dec 1, 2026 | 2026-11-30 |
| [Retool for Startups: Retool free for a year, value up to $60K](https://freetierfinder.com/promo/retool-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [RoboForm: 40% off new RoboForm subscriptions](https://freetierfinder.com/promo/roboform) | Black Friday deal | Nov 30, 2026 | 2026-11-30 |
| [Runable for Startups: $5,000 in credits](https://freetierfinder.com/promo/runable-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Runware Startup Program: Up to $1,000 in free credits for bootstrapped and pre-seed teams, no deposit](https://freetierfinder.com/promo/runware-startup-program) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Runway: 125 one-time free credits for AI video](https://freetierfinder.com/promo/runway) | One-time credits | No end date stated | 2026-11-21 |
| [Runway: Save 44% on the first year of annual plans, plus 25% off Kling 4.0 generations](https://freetierfinder.com/promo/runway) | Black Friday deal | Dec 1, 2026 | 2026-11-30 |
| [Scaleway Startup Program: Up to €36,000 in cloud credits; the Founders Program gives up to €1,000](https://freetierfinder.com/promo/scaleway-startup-program) | Startup credits | Ongoing program; terms can change | 2026-11-22 |
| [SocialBee: 50% off yearly plans or 70% off 3 months with code SOCIALBEEBF26](https://freetierfinder.com/promo/socialbee) | Black Friday deal | Nov 30, 2026 | 2026-11-30 |
| [Stripe Atlas: $2,500 in Stripe credits plus $50,000+ in partner discounts](https://freetierfinder.com/promo/stripe-atlas) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Submagic: Up to 60% off yearly plans with price locked while subscribed](https://freetierfinder.com/promo/submagic) | Black Friday deal | Ended (checked 2026-12-03 00:00 UTC) | 2026-12-03 |
| [Suno: Extra 30% off annual plans in the Black Friday sale](https://freetierfinder.com/promo/suno) | Black Friday deal | Dec 1, 2026, 6:00 PM PT (2026-12-02 02:00 UTC) | 2026-11-30 |
| [Surfer: Cyber Week: 30% off the first year of annual plans](https://freetierfinder.com/promo/surfer) | Black Friday deal | Dec 4, 2026, 23:00 UTC (2026-12-04 23:00 UTC) | 2026-12-03 |
| [Swarms Cloud: Half off 3 months of Pro or Premium, $15 free credits with SWARMSFLASH](https://freetierfinder.com/promo/swarms-cloud) | Black Friday deal | Dec 2, 2026 (Pacific time) | 2026-11-30 |
| [Synthesia: Black Friday and Cyber Week: Pro first month $19, yearly Pro $44 a month](https://freetierfinder.com/promo/synthesia) | Black Friday deal | Dec 7, 2026, 07:59 UTC (2026-12-07 07:59 UTC) | 2026-12-06 |
| [TablePlus: 25% off perpetual licenses with code BLACK_FRIDAY_2026](https://freetierfinder.com/promo/tableplus) | Black Friday deal | Limited time; no end date stated | 2026-12-06 |
| [Tavily for Startups: Up to 100K Tavily API credits for 6 months](https://freetierfinder.com/promo/tavily-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Together AI Startup Accelerator: Up to $50K in free platform credits; startups with up to $5M raised get up to $15K](https://freetierfinder.com/promo/together-ai-startup-accelerator) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [Topaz Labs: Cyber Monday: up to 67% off Topaz apps and bundles](https://freetierfinder.com/promo/topaz-labs) | Black Friday deal | Ended (checked 2026-12-03 00:00 UTC) | 2026-12-03 |
| [Tower: Up to 50% off the first year of Basic or Pro](https://freetierfinder.com/promo/tower) | Black Friday deal | Dec 7, 2026, 11:00 UTC (2026-12-07 11:00 UTC) | 2026-12-06 |
| [Tripo AI: Up to 65% off with 2 months of bonus credits](https://freetierfinder.com/promo/tripo-ai) | Black Friday deal | Ended (checked 2026-12-03 00:00 UTC) | 2026-12-03 |
| [TypingMind: Cyber Monday: 60% off Premium lifetime with code BLACKFRIDAY2026](https://freetierfinder.com/promo/typingmind) | Black Friday deal | Nov 30, 2026 | 2026-11-30 |
| [Unkey for Startups: $1,000 a month in Unkey credits for 12 months](https://freetierfinder.com/promo/unkey-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [VEED: 30% off annual plans or your first month with code BLACKFRIDAY30](https://freetierfinder.com/promo/veed) | Black Friday deal | Dec 2, 2026 | 2026-11-30 |
| [Vercel AI Gateway: Free Nemotron 3.5 Lightning on AI Gateway](https://freetierfinder.com/promo/vercel-ai-gateway) | Limited-time free model | No end date stated | 2026-11-21 |
| [Vercel AI Gateway: Reflection AI Beam 1.0 Contributor free on AI Gateway](https://freetierfinder.com/promo/vercel-ai-gateway) | Limited-time free model | No end date stated | 2026-12-06 |
| [Vercel AI Gateway: Fish Audio S3 Pro and Transcribe 2 Pro free on AI Gateway through December 31](https://freetierfinder.com/promo/vercel-ai-gateway) | Limited-time free model | Dec 31, 2026 | 2026-12-06 |
| [Vercel AI Gateway: Parallel web search in fast mode free on AI Gateway through January 31, 2027](https://freetierfinder.com/promo/vercel-ai-gateway) | Limited-time free model | Jan 31, 2027 | 2026-12-06 |
| [Vercel for Startups: Up to $30,000 in Flexible Commitment Amount, plus Enterprise-tier access](https://freetierfinder.com/promo/vercel-for-startups) | Startup credits | Ongoing program; terms can change | 2026-11-21 |
| [WordPress.com: 25% off new annual and multi-year plans](https://freetierfinder.com/promo/wordpress-com) | Black Friday deal | Dec 1, 2026, 11:59 PM UTC (2026-12-01 23:59 UTC) | 2026-11-30 |
| [Zapier: Zapier MCP tool calls use no tasks through January 5, 2027](https://freetierfinder.com/promo/zapier) | Limited-time free usage | Jan 5, 2027, 12:00 PM ET (2027-01-05 17:00 UTC) | 2026-12-06 |

## Report an outdated entry

Open an issue with the [Report outdated entry](../../issues/new?template=report-outdated.md) template and include a link to the vendor's official page. To propose a new tool, use [Suggest a tool](../../issues/new?template=suggest-tool.md).

## License

The data in `data/` is licensed under [CC BY 4.0](LICENSE). Attribute "Free Tier Finder (https://freetierfinder.com)". Scripts in `scripts/` are MIT licensed.

## Citation

See [CITATION.cff](CITATION.cff).
