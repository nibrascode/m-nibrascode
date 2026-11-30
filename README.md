# m.nibrascode.com

Public privacy policies for NibrasCode (Mahir Aliyev) Android apps.

- Site: https://m.nibrascode.com
- Contact: nibrascode@gmail.com
- This is a static site on GitHub Pages (branch `main`, no Actions workflow).
- No analytics, ads or third-party trackers. Fonts are self-hosted.

## Languages

Sixteen languages: English, Arabic, Azerbaijani, Turkish, Russian, French, German, Spanish, Portuguese, Indonesian, Urdu, Persian, Hindi, Chinese, Japanese and Korean. Arabic, Urdu and Persian are right-to-left. English is at the root; other languages use a prefix, for example `/az/nova/`.

## Rebuild

```bash
cd src && PYTHONPATH=. python3 build.py
```

Policy texts live in `src/apps.py`. Icons are in `icons/`.
