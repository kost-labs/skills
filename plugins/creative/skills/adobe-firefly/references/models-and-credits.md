# Models and credits

Prices checked 2026-12-13 against Adobe's "Partner models in Adobe products" page (updated Dec 8, 2026) and "Generative credits FAQ" (updated Nov 27, 2026). Prices marked * are "for a limited time" on Adobe's page. Both model lists were checked the same day in the web app. **Always confirm in the model picker, which shows the cost on the Generate button** (signed in only). Promotions can make a model unlimited for weeks.

Settings for each model (ratios, resolution, quality, reference limits) are in `settings-and-references.md`.

## The two model pickers (Dec 13, 2026)

Firefly has two image pages with different model lists (see `web-app.md`).

**Newer page, firefly.adobe.com/image-generate (main page): 16 image models.**

- **Adobe models:** Firefly Image 5 (crown), Firefly Image 4.
- **Partner models** (crown): GPT Image 2, GPT Image 2.5 Flare, GPT Image 2.5 Sunburst, GPT Image 2.6 Flare, GPT Image 2.6 Sunburst, Gemini Nano Banana 2.1 (the default), Gemini 3.1 (Nano Banana 2), Gemini 3.0 (Nano Banana Pro), Gemini Nano Banana 3 (marked new), HUMAIN Image 1, Flux 3 Image, Kling Image 4.0, MAI Image 2.7, MAI Image 2.7 Flash.

**Older page, firefly.adobe.com/generate/image: 21 image models** in this order:

- **Adobe models** ("Commercially safe"): Firefly Image 5, Firefly Image 4 Ultra, Firefly Image 4, Firefly Image 3.
- **Partner models** ("Models created by others"): Gemini 3.1 (Nano Banana 2) (the default), GPT Image 2.5 Flare, GPT Image 2.5 Sunburst, GPT Image 2.6 Flare, GPT Image 2.6 Sunburst, GPT Image 2, Gemini Nano Banana 2.1, Gemini 3 (Nano Banana Pro), FLUX.2 [pro], FLUX.1 Kontext [max], GPT Image 1, FLUX1.1 [pro] Ultra Raw, FLUX1.1 [pro] Ultra, FLUX.1 Kontext [pro], FLUX1.1 [pro], Runway Gen-4 Image, HUMAIN Image 1.

Firefly Image 5, Image 4 Ultra and the partner group carry a crown (premium) mark.

Only on the newer page: Nano Banana 3, Flux 3 Image, Kling Image 4.0, MAI Image 2.7 and 2.7 Flash. Only on the older page: Firefly Image 3 and 4 Ultra, GPT Image 1, FLUX.2 [pro], both FLUX.1 Kontext models, the three FLUX1.1 [pro] models and Runway Gen-4 Image.

## Plans

| Plan | Monthly generative credits |
|---|---|
| Firefly Free | none; limited complimentary generations |
| Firefly Standard | 2,000 |
| Firefly Pro | 4,000 |
| Firefly Pro Plus | 10,000 |

Standard features on Adobe models (Text to Image, Generative Fill, Generative Expand, Text to Vector, Scene to Image) are unlimited on paid Firefly plans and Creative Cloud Pro. Partner models, video and audio spend credits. (Adobe community post, Nov 30, 2026.)

## Adobe's own image models

| Model | Images per run | Credits | Notes |
|---|---|---|---|
| Firefly Image 3 | 4 | standard (unlimited on paid plans) | Fast mode on by default; upscaling a Fast result costs 1 credit per image. Full style panels. |
| Firefly Image 4 | 4 | standard | full style panels; Prompt enhancement on by default |
| Firefly Image 4 Ultra | 1 | 20 | as Image 4 |
| Firefly Image 5 | 1 | 10 (often promoted as unlimited) | 1K or 2K, one reference image, no style panels. 1,024-character prompt limit. In use (Dec 2026) it gave strong single features but bent simple shapes (flat discs became balls). |
| Firefly Custom Models (beta) | | 500 to train, 20 per image | train on your own style or character |

## Partner image models (credits per generation)

| Model | Maker | Credits | Good for |
|---|---|---|---|
| Gemini 3 (Nano Banana Pro) | Google | 40* | long prompts, keeping a character from references (14 on the newer page, 6 on the older), following "don't" lists, small details (counts still drift). 1K, 2K, 4K. Google Search toggle. |
| Gemini Nano Banana 2.1 | Google | not on Adobe's page (Dec 8 update) | 14 references; 1K, 2K, 4K; same wide ratio list as Nano Banana 2; default model on the newer page |
| Gemini Nano Banana 3 | Google | not on Adobe's page (Dec 8 update) | newest Google model (newer page only); 13 references; up to 8K; Thinking level setting |
| Gemini 3.1 (Nano Banana 2) | Google | 1K 20, 2K 20, 4K 30* (512 not listed) | cheaper exploration; often unlimited by promotion. Weaker on fine detail. Widest ratio list (8:1 to 1:8). |
| GPT Image 2 | OpenAI | Low 5, Medium 20, High 80 | text in images, layout; 16 references on the newer page, 6 on the older |
| GPT Image 2.5 / 2.6 (Flare, Sunburst) | OpenAI | Low 5*, Medium 20*, High 40* (2K); Extra High and Max not priced on the page read | as above. Newer page: all four have 12 ratios, 16 references and Quality up to Max. Older page: Flare has only 3:2, 1:1, 2:3. |
| GPT Image 1 | OpenAI | not on the page read | older; 3 ratios, one Subject image |
| FLUX1.1 [pro], FLUX.1 Kontext [pro] / [max] | Black Forest Labs | 10* | Kontext: image editing with up to 4 references. FLUX1.1 [pro]: no references. |
| FLUX1.1 [pro] Ultra / Ultra Raw | Black Forest Labs | 20 | high resolution; one reference |
| FLUX.2 [pro] | Black Forest Labs | 20* | 10 ratios, up to 4 references |
| FLUX.2 klein 4B | Black Forest Labs | 5* | fast drafts. Not in the Generate picker Dec 13. |
| FLUX 3 Image | Black Forest Labs | 768px 15*, 1K 20*, 1.5K 25*, 2K 35*, 4K 175* | newer page only; 10 references, 16 ratios; watch the 4K price |
| Runway Gen-4 Image (720p) / Frames and Gen-4 (1080p) | Runway | 20 / 40* | no references in Generate |
| HUMAIN Image 1 | HUMAIN | 50 | no references on either page |
| MAI Image 2.7 / 2.7 Flash | Microsoft | not shown on page read | newer page only; 5 references, no resolution setting |
| Kling Image 4.0 | Kuaishou | not shown on page read | newer page only; 10 references; 2K to 8K; Series mode, up to 9 images per run |
| Qwen-Image-Edit-2511 | Alibaba | 5 | Firefly Boards only |

## Upscale and enhance

| Tool | Credits |
|---|---|
| Firefly Upscaler 2, Topaz Gigapixel, Sharpen, Denoise | 10 up to 25 MP; 20 from 25 to 56 MP |
| Topaz Bloom | 35 (1 to 9 MP) |

## Editing features (Photoshop and Firefly, from the credits FAQ)

Remove Tool (related elements) 10; Relight 30; Generative Restyle 80 per custom slider; Harmonize 5; Enhance edge 20; Rotate Object 20; Turntable 20.

## Video (reference only)

Firefly video: 1080p 24fps 100 per second, 720p 50, 540p 20, 4K 150. Partner video models include Veo 3.1 (50* per second) and Fast (20*), Kling 3.0 / 4.0, Seedance 2.0 / 2.5, Luma Ray, Runway Gen-4.5 and Aleph, Gemini Omni Flash 1.2, HUMAIN Video 1, FLUX 3 Video. See Adobe's partner-models page for per-second rates.

## Budgeting a series

- A 32-page picture book with ~16 full-page illustrations, a character sheet and covers took about 25 generations at 40 credits on Nano Banana Pro, roughly 1,000 credits, including redos after two review rounds (Dec 2026). Plan for about 1.5 tries per page.
- Explore on a cheap or promoted model first; switch to the paid model only once the design is settled.
- Keep a running credit total in the prompt log and tell the user before a paid run if no budget was set.
