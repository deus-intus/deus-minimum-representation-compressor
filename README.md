# `deus-minimum-representation-compressor`

**Task-Specific Structured Context Compressor (`R* = argmin C(R)` subject to `F(R) >= F_required`)**

[![License: MIT](https://img.shields.io/badge/License-MIT-33CFFF.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B%20(Zero%20Deps)-0A57D6.svg)](https://www.python.org/)
[![Sovereign AI](https://img.shields.io/badge/Deus%20Intus-Sovereign%20AI-4ade80.svg)](https://deusintus.co.uk/blog/sovereign-ai-uk-guide)

Zero-dependency Python reference implementation for selecting and projecting only the minimal subset of structured records and fields required to answer a specific query before sending context to an LLM.

## 5-Second Quickstart (Zero Dependencies)

```bash
git clone https://github.com/deus-intus/deus-minimum-representation-compressor.git
cd deus-minimum-representation-compressor
python3 deus_minimum_representation_compressor.py --demo
python3 -m unittest -v test_compressor.py
```

## Scope & Honest Benchmarks

- **Measured Structured Extraction Demo:** Filters 30 ERP JSON records (`3,601` tokens) down to the exact matching record & required fields (`50` tokens) in ~`1 ms` with deterministic SHA-256 receipting.
- **Honest Boundary:** Applies strictly to task-specific structured record/field selection (JSON, SQL, ERP, API payloads) — does **not** claim universal compression for open-ended creative prose.

---

## Support Sovereign AI (Buy Me a Drink)

All core developer utilities in this suite are free and MIT-licensed so anyone can run local-first, private AI without monthly SaaS rent.

- **Buy Me a Drink / Support Open-Source:** [Buy Deus Intus a Drink (Stripe — choose any amount from £3)](https://donate.stripe.com/eVqcN4a7L2UEfQSe6ceME0o) · [Deus Pay (`deusintus.co.uk/pay`)](https://deusintus.co.uk/pay)
- **Read the UK Sovereign AI Guide:** [deusintus.co.uk/blog/sovereign-ai-uk-guide](https://deusintus.co.uk/blog/sovereign-ai-uk-guide)
- **Explore Sovereign Culture & Unite:** [deusintus.com](https://deusintus.com)
- **Founding Early Adopters & Turnkey Business Packs:** [deusintus.co.uk/private-access](https://deusintus.co.uk/private-access)

---

## License

MIT License — Copyright (c) 2026 **Deus Intus Ltd** (Company No. 17209569, Registered in England & Wales). UK Registered Trade Mark No. `UK00004416539`.
