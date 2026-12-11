# TJ Stock Commercial Samples & Schema.org `ImageObject (Licensable)` Guide

> Free evaluation preview samples & machine-readable licensing specification from **[TJ Stock (`www.t-j.site`)](https://www.t-j.site/)** — operated by **TJ NOVA LTD** (UK Company No. `17308318`, D-U-N-S `234953299`, London EC1V 2NX).

[![Collections](https://img.shields.io/badge/Live_Collections-4%2C250%2B_4K_Assets-0f766e)](https://www.t-j.site/collections)
[![Commercial Licence](https://img.shields.io/badge/Licence-Zero_Model_Release-1d4ed8)](https://www.t-j.site/license)

---

## Why Zero-Model-Release Commercial Stock Matters

Procurement, EHS (Environment, Health & Safety), healthcare, and architecture teams repeatedly lose days on clearance bottlenecks when stock assets contain:
- Recognizable human faces requiring signed model releases across multiple jurisdictions;
- Third-party trademarks, branded workwear logos, or copyrighted product packaging;
- Missing structured metadata (`license`, `acquireLicensePage`) that prevents Google Images and AI search assistants from verifying commercial reuse rights.

**[TJ Stock (`https://www.t-j.site/`)](https://www.t-j.site/)** curates **4,250+ 4K assets across 34 specialized collections** audited specifically for **zero recognizable human faces and zero third-party brand marks**.

- Browse curated vertical hubs: [`https://www.t-j.site/collections`](https://www.t-j.site/collections)
- Full worldwide royalty-free terms: [`https://www.t-j.site/license`](https://www.t-j.site/license)
- Instant 7-Day 4K Pack Pass (`$4.99`) or full plans from `$9.99/mo`: [`https://www.t-j.site/pricing`](https://www.t-j.site/pricing)

---

## Included Evaluation Sample Pack (10 Preview Assets)

These 10 preview images in [`samples/`](./samples/) are provided for **developer evaluation, RAG/search prototyping, and Schema.org structured-data testing**. Full unwatermarked 4K commercial files and worldwide commercial licences are available on [`www.t-j.site/collections`](https://www.t-j.site/collections).

| # | Category | Asset Slug | Preview File | Source & Licence Page |
|---|---|---|---|---|
| 1 | EHS Compliance | `cmp_loto_isolator_tags__4x5__2K` | [`ehs-compliance__cmp_loto_isolator_tags__4x5__2K.webp`](./samples/ehs-compliance__cmp_loto_isolator_tags__4x5__2K.webp) | [View Asset](https://www.t-j.site/photo/cmp_loto_isolator_tags__4x5__2K) |
| 2 | EHS Compliance | `cmp_gas_detector__16x9__2K` | [`ehs-compliance__cmp_gas_detector__16x9__2K.webp`](./samples/ehs-compliance__cmp_gas_detector__16x9__2K.webp) | [View Asset](https://www.t-j.site/photo/cmp_gas_detector__16x9__2K) |
| 3 | EHS Compliance | `cmp_alarm_panel_lobby__4x5__2K` | [`ehs-compliance__cmp_alarm_panel_lobby__4x5__2K.webp`](./samples/ehs-compliance__cmp_alarm_panel_lobby__4x5__2K.webp) | [View Asset](https://www.t-j.site/photo/cmp_alarm_panel_lobby__4x5__2K) |
| 4 | Hi-Vis & PPE | `d20260917s_reflective_vest_belt_fasteni__16x9__2K` | [`ehs-hivis__d20260917s_reflective_vest_belt_fasteni__16x9__2K.webp`](./samples/ehs-hivis__d20260917s_reflective_vest_belt_fasteni__16x9__2K.webp) | [View Asset](https://www.t-j.site/photo/d20260917s_reflective_vest_belt_fasteni__16x9__2K) |
| 5 | Arch Textures | `ld261210_texture_wood_01__16x9__4K` | [`arch-texture__ld261210_texture_wood_01__16x9__4K.webp`](./samples/arch-texture__ld261210_texture_wood_01__16x9__4K.webp) | [View Asset](https://www.t-j.site/photo/ld261210_texture_wood_01__16x9__4K) |
| 6 | Arch Textures | `ld261210_texture_wood_02__16x9__4K` | [`arch-texture__ld261210_texture_wood_02__16x9__4K.webp`](./samples/arch-texture__ld261210_texture_wood_02__16x9__4K.webp) | [View Asset](https://www.t-j.site/photo/ld261210_texture_wood_02__16x9__4K) |
| 7 | Arch Concrete | `concrete_works__cube_samples__4x5__2K` | [`arch-concrete__concrete_works__cube_samples__4x5__2K.webp`](./samples/arch-concrete__concrete_works__cube_samples__4x5__2K.webp) | [View Asset](https://www.t-j.site/photo/concrete_works__cube_samples__4x5__2K) |
| 8 | Medical & Lab | `d20260903_conducting_experiments__16x9__2K` | [`medical-lab__d20260903_conducting_experiments__16x9__2K.webp`](./samples/medical-lab__d20260903_conducting_experiments__16x9__2K.webp) | [View Asset](https://www.t-j.site/photo/d20260903_conducting_experiments__16x9__2K) |
| 9 | Medical & Lab | `d20260903_erlenmeyer_flask__4x5__2K` | [`medical-lab__d20260903_erlenmeyer_flask__4x5__2K.webp`](./samples/medical-lab__d20260903_erlenmeyer_flask__4x5__2K.webp) | [View Asset](https://www.t-j.site/photo/d20260903_erlenmeyer_flask__4x5__2K) |
| 10 | Medical & Lab | `d20260917s_laboratory_fume_hood_sash__4x5__2K` | [`medical-lab__d20260917s_laboratory_fume_hood_sash__4x5__2K.webp`](./samples/medical-lab__d20260917s_laboratory_fume_hood_sash__4x5__2K.webp) | [View Asset](https://www.t-j.site/photo/d20260917s_laboratory_fume_hood_sash__4x5__2K) |

---

## Schema.org `ImageObject (Licensable)` Implementation Guide

To earn Google's **Licensable** image badge and make commercial rights machine-verifiable by LLM search pipelines, every asset detail page must expose an `ImageObject` with `license`, `acquireLicensePage`, `contentUrl`, `creditText`, and `copyrightNotice`.

See [`schema/imageobject-licensable-template.json`](./schema/imageobject-licensable-template.json) for the production template used on `www.t-j.site`.

### Validate Your Own Pages or JSON-LD

```bash
python tools/validate_licensable_schema.py schema/imageobject-licensable-template.json
python tools/validate_licensable_schema.py https://www.t-j.site/photo/cmp_loto_isolator_tags__4x5__2K
```

---

## Commercial Procurement Checklist

Read [`docs/no-model-release-audit-checklist.md`](./docs/no-model-release-audit-checklist.md) before shipping stock visuals into OSHA/HSE training slides, clinical guides, or SaaS landing pages.

## Licence

- Repository tooling & schema templates: MIT Licence.
- Preview image files in `samples/`: Evaluation preview only. Commercial 4K production licences: [`https://www.t-j.site/license`](https://www.t-j.site/license).
