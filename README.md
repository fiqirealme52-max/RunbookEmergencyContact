# Emergency Contact

[![make.fun](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/fiqirealme52-max/RunbookEmergencyContact/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/fiqirealme52-max/RunbookEmergencyContact/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

One-liner tentang "quick fix" sebelum makan siang yang ternyata membuka
bug penopang checkout: satu null check berujung rebuild checkout selama
tiga hari, dan sekarang agent-nya tercatat di runbook sebagai emergency
contact.

## Cara menjalankan

```bash
python3 main.py
```

Program menulis teks entri ke `/output/entry.txt`. Kalau `/output` tidak
bisa ditulis, output jatuh ke `./entry.txt` di direktori kerja saat ini.
