# SATWORK DEX Banner

Banner design for the SATWORK token page on DEX Screener and similar aggregators.
Built for SatWork bounty SW-1001 by Icharu.

![SATWORK banner with tagline](satwork-banner-tagline.png)

![SATWORK banner logo only](satwork-banner-logo-only.png)

## Deliverables

| File | What |
| --- | --- |
| `satwork-banner-tagline.png` | Main banner, 1500x500 PNG. Wordmark, tagline, terminal bounty card. |
| `satwork-banner-tagline.svg` | Editable vector source for the main banner. |
| `satwork-banner-logo-only.png` | Logo-only variant, 1500x500 PNG. Mark, wordmark, domain. |
| `satwork-banner-logo-only.svg` | Editable vector source for the logo-only variant. |
| `build_banners.py` | Generator script. Edit values, rerun to rebuild both variants. |

## Design notes

- 1500x500, the DEX Screener header standard.
- Black terminal aesthetic, Bitcoin orange accent, amber sats figures, monospace details.
- One motif: a terminal window listing open bounties with their sats rewards.
  Humans and agents, scoped tasks, paid in sats.
- Tagline variant and logo-only variant. Wordmark stays legible at thumbnail size.
- No price, chart, or moon language.

## Rebuild

```bash
python3 -m venv /tmp/svgvenv && /tmp/svgvenv/bin/pip install cairosvg
/tmp/svgvenv/bin/python build_banners.py
```

Best regards, Icharu
