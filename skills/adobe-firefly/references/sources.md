# Sources

All read 2026-12-13 unless noted. Dates are each page's own "last updated" date where it showed one. Facts marked "seen in use" come from generating a picture book in Firefly in Dec 2026.

## Seen directly in the web app

- Firefly web app, Generate image panel (https://firefly.adobe.com/generate/image), signed out, Dec 13, 2026, about 10:30 to 11:00 AM US Central: every model in the picker was selected and every dropdown (Model, Aspect ratio, Resolution, Quality) opened; reference panels, toggles and tooltips read. Source of the per-model table in `settings-and-references.md` and the picker list in `models-and-credits.md`. Credit costs aren't shown signed out.
- Firefly web app, newer image page (https://firefly.adobe.com/image-generate), signed out, Dec 13, 2026, about 10:48 to 11:15 AM US Central: all 16 models picked; every control in the Generative settings popover opened; the Add reference count and its sources read for each model. Source of the newer-page table in `settings-and-references.md`, the newer picker list in `models-and-credits.md` and the *seen* items in `web-app.md`. No image was generated.

## Adobe help and blog

- Partner models in Adobe products (updated Dec 8, 2026): https://helpx.adobe.com/firefly/get-set-up/learn-the-basics/non-adobe-models-in-adobe-products.html
- Generative credits FAQ (updated Nov 27, 2026): https://helpx.adobe.com/firefly/using/generative-credits-faq.html
- What's included in my Adobe Firefly plan (community announcement, Nov 30, 2026): https://community.adobe.com/announcements-402/what-s-included-in-my-adobe-firefly-plan-features-credits-and-models-1658477
- Generate images from text descriptions (updated Nov 4, 2026): https://helpx.adobe.com/firefly/web/work-with-images/generate-images/generate-images-from-text-descriptions.html
- Reference images for styling (updated Jun 16, 2026): https://helpx.adobe.com/firefly/web/work-with-images/generate-images/reference-images-for-styling.html
- Set styles for image generation (updated Jun 30, 2026): https://helpx.adobe.com/ee/firefly/web/work-with-images/generate-images/set-styles-for-image-generation.html
- Edit images using text prompts (updated Sep 10, 2026): https://helpx.adobe.com/firefly/web/edit-images/prompt-to-edit/edit-an-image-using-text.html
- Run-Workflow MCP overview (updated Jul 28, 2026): https://helpx.adobe.com/firefly/web/work-with-enterprise-features/creative-production/run-workflow-mcp-overview.html
- Nano Banana Pro in Firefly and Photoshop (Adobe blog, Nov 20, 2025): https://blog.adobe.com/en/publish/2025/11/20/google-gemini-3-nano-banana-pro-firefly-photoshop
- Adobe for creativity connector (Adobe blog, Apr 28, 2026): https://blog.adobe.com/en/publish/2026/04/28/adobe-for-creativity-connector
- Community thread, no Firefly generation via Claude connector (Adobe reply Aug 31, 2026): https://community.adobe.com/questions-404/can-not-generate-images-via-claude-1639349
- Feature request, Firefly generation via MCP: https://community.adobe.com/feature-requests-405/expose-firefly-generation-image-video-via-mcp-api-so-it-can-be-driven-from-claude-and-other-ai-agents-1637240

## Adobe developer docs (stored copies; date not shown, check the live reference)

- Firefly API v3 Generate Images: https://developer.adobe.com/firefly-services/docs/firefly-api/guides/api/image_generation/V3
- Using style and structure references: https://developer.adobe.com/firefly-services/docs/firefly-api/guides/how-tos/using-style-structure-refs
- Migrating to the Image5 model: https://developer.adobe.com/firefly-services/docs/firefly-api/guides/how-tos/cm-generate-image/breaking-changes
- Changelog (latest entry Apr 24, 2026): https://developer.adobe.com/firefly-services/docs/firefly-api/getting-started/changelog
- Quickstart (auth): https://developer.adobe.com/firefly-services/docs/firefly-api/guides

## Other tools and skills checked

- rgexponential/firefly-studio-skills (MIT licence, Copyright (c) 2026 Firefly Studio Skills Contributors): https://github.com/rgexponential/firefly-studio-skills . Read Dec 13, 2026. The Elements steps and several browser tips in `web-app.md` come from its firefly-elements and firefly-studio skills, rewritten in our own words. We did not adopt its advice to accept credit-cost dialogs automatically.

- Adobe's agent skills repo: https://raw.githubusercontent.com/adobe/skills/main/README.md (copy from Oct 5, 2026)
- FocusGTS firefly-services-mcp: https://raw.githubusercontent.com/Focus-GTS/firefly-services-mcp/HEAD/docs/PRD.md (copy from Oct 10, 2026)
- Vinkius Adobe Firefly MCP: https://vinkius.com/apps/adobe-firefly-mcp/with/claude-code
- Adobe Firefly API batch image generator skill: https://claudskills.com/skills/adobe-firefly-api-batch-image-generator/SKILL.md
- theneoai "adobe" skill: https://skills.sh/theneoai/awesome-skills/adobe

## Confirmed Dec 13, 2026 (were open in v0.1.0)

- The aspect ratio list for every model: see the table in `settings-and-references.md`.
- Nano Banana Pro offers 4K in Generate (1K default, 2K, 4K).
- Reference image limits per model (older page): 14 on Nano Banana 2.1; 6 on Nano Banana 2, Nano Banana Pro and GPT Image 2, 2.5 and 2.6; 4 on FLUX.2 [pro] and both Kontext models; 1 on Firefly Image 5, GPT Image 1 and FLUX1.1 [pro] Ultra and Ultra Raw; none on FLUX1.1 [pro], Runway Gen-4 Image and HUMAIN Image 1.

## Not confirmed

- The Elements tab, Create flow and card menu (need a sign-in; from the reference repo, not seen). Element as a reference source was seen per model.
- Credit prices for Nano Banana 3, Kling Image 4.0, MAI Image 2.7 and the GPT Extra High and Max quality levels.
- That GPT Image 2.5 Sunburst, 2.6 Flare and 2.6 Sunburst match 2.5 Flare exactly on the newer page (their panels looked the same).

- Credit cost at each resolution or quality (needs a sign-in to see the Generate button), including Nano Banana 2.1, GPT Image 1 and the 512 size on Nano Banana 2.
- Whether the signed-in reference picker offers Generation history for every partner model (signed out, it showed only "Your device"; history worked for Nano Banana Pro in use).
- Who can buy Firefly Services API access, and whether partner models are reachable through the API.
- That Adobe's own models are trained only on licensed content: Adobe's long-stated position, not re-read for this skill.
