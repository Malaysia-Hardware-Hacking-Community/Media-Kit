# LinkedIn and Discord

[Blank post and Story backgrounds](../../posts/backgrounds/README.md) · [Editable SVGs](src/) · [PNG exports](png/) · [Dimensions and file sizes](sizes.csv)

| Use | Pixels | Source and limits |
|---|---|---|
| LinkedIn Page cover | 1512 × 256 | [Page specifications](https://www.linkedin.com/help/linkedin/answer/a563309) |
| Legacy ratio | 2000 × 600 | [Original banner](../../assets/Linkedin_Banner.png), retained for historical use |
| LinkedIn Page logo | 400 × 400 | [Page specifications](https://www.linkedin.com/help/linkedin/answer/a563309), 3 MB |
| LinkedIn post | 1080 × 1080 and 1080 × 1350 | [Photos](https://www.linkedin.com/help/linkedin/answer/a527229), 5 MB |
| LinkedIn wide post | 1200 × 627 | [Page URL previews](https://www.linkedin.com/help/linkedin/answer/a563309) and [photo limits](https://www.linkedin.com/help/linkedin/answer/a527229) |
| Discord server banner | 1920 × 1080 | [Server banners](https://support.discord.com/hc/en-us/articles/360028716472-Server-Banners), resizes to 960 × 540 |
| Discord invite | 1920 × 1080 | [Invite backgrounds](https://support.discord.com/hc/en-us/articles/4415841146391-Server-Invite-Background) |
| Discord announcement | 1080 × 1080 | UNVERIFIED SIZE. Use as a placeholder. |

## Edit the posts

Install [the fonts](../../brand/typography/README.md). Choose announcement, recruitment, event or workshop. In Inkscape, replace every bracketed field in each language layer and remove the language label if unnecessary. Use the local display family for translated text. Export each language separately with `python scripts/export_social.py`. Save personal copies separately before using `--build`, which restores all 31 sources. This produces 104 localised PNGs and five text-free or fixed-logo graphics.

## Placement

PROPOSED – needs Gabe's approval. Keep the left quarter of the LinkedIn cover clear for the Page icon. The exact overlay is UNVERIFIED. Check the crop on desktop and mobile. The revised horizontal artwork sits near the centre, away from the lower right.

The Discord banner reserves the upper 96 px at double resolution. The invite leaves the centre clear. Use only when the server already has the appropriate perk, typically Level 2 for the banner and Level 1 for invites. Both use monochrome hardware illustrations from the [website parts sheet](https://github.com/Malaysia-Hardware-Hacking-Community/org-website/blob/d4fa87395eed02effa80810a64bf5bfaa7930d1f/src/assets/pictograms/parts.svg), with [local copies](artwork/) and no logo or wording. MISSING – decision needed on a separate branded server banner.

Discord icon and scheduled event dimensions remain UNVERIFIED and are omitted. The [website tour](../../posts/README.md) provides a six-page document carousel, individual stills and editable post sources. No platform upload was made.
