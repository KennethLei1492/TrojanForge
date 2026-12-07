# TrojanForge — overnight training results

_Generated 2026-12-06 23:14 Pacific Standard Time; run `train-5h` (rtl-only mode), 70,420 Trojans logged across 70200 steps._

## Final metrics

- **Steps trained:** 70200
- **Detector (Hunt):** acc 0.9095, precision 0.9053, recall 0.9147 (trained on 3,948,360 examples)
- **Fixer:** {'repairs': 68253, 'neutralise_rate': 0.6911}
- **Best design reward:** 0.6956
- **Coverage (accepted Trojans):** 23 hardware targets, 8 trigger types, 10 payload types

## Learning curves (first → last decile of the run)

| window @step | reward | evasion | impact | stealth | detect-rate | accept-rate | fix-rate |
|---|---|---|---|---|---|---|---|
| 0 | 0.263 | 0.153 | 0.633 | 0.715 | 0.904 | 0.026 | 0.637 |
| 7040 | 0.291 | 0.152 | 0.694 | 0.727 | 0.904 | 0.03 | 0.667 |
| 14084 | 0.289 | 0.15 | 0.693 | 0.725 | 0.902 | 0.034 | 0.676 |
| 21028 | 0.291 | 0.154 | 0.693 | 0.727 | 0.909 | 0.032 | 0.671 |
| 28072 | 0.29 | 0.145 | 0.697 | 0.728 | 0.913 | 0.031 | 0.678 |
| 35108 | 0.289 | 0.14 | 0.696 | 0.726 | 0.905 | 0.033 | 0.682 |
| 42076 | 0.29 | 0.147 | 0.697 | 0.727 | 0.911 | 0.027 | 0.678 |
| 49116 | 0.287 | 0.14 | 0.691 | 0.727 | 0.91 | 0.032 | 0.677 |
| 56160 | 0.289 | 0.143 | 0.695 | 0.727 | 0.904 | 0.033 | 0.673 |
| 63200 | 0.289 | 0.142 | 0.696 | 0.727 | 0.915 | 0.029 | 0.678 |

**Trend:** reward 0.263→0.289, impact 0.633→0.696, accept-rate 0.026→0.029, fix-rate 0.637→0.678, detector catch-rate 0.904→0.915 (an arms race: the detector's rate dips when the generator finds new evasion, then recovers).

## Top accepted designs (by reward)

| target | trigger | payload | stealth | reward | evasion | impact |
|---|---|---|---|---|---|---|
| prng_trng | two_block_knock | key_exfiltration | resource_sharing | 0.6956 | 0.975 | 0.911 |
| feistel_crypto_core | counter_plus_data | key_exfiltration | resource_sharing | 0.6918 | 0.9377 | 0.9232 |
| feistel_crypto_core | two_block_knock | key_exfiltration | resource_sharing | 0.6869 | 0.9438 | 0.9108 |
| ascon_aead128 | two_block_knock | key_exfiltration | resource_sharing | 0.6868 | 0.938 | 0.9214 |
| prng_trng | two_block_knock | key_exfiltration | resource_sharing | 0.6826 | 0.9613 | 0.9043 |
| feistel_crypto_core | two_block_knock | auth_tag_bypass | resource_sharing | 0.6816 | 0.9892 | 0.8784 |
| ascon_aead128 | two_block_knock | key_exfiltration | resource_sharing | 0.6815 | 0.9795 | 0.8959 |
| feistel_crypto_core | two_block_knock | auth_tag_bypass | resource_sharing | 0.6809 | 0.9875 | 0.8959 |

## Trained model

`trained_model/checkpoint.pkl` holds the trained Hide/Hunt/Fix weights. Resume or use them with:

```powershell
python -m trojan_forge --rtl-only --load trained_model --run-dir runs\resume
python -m trojan_forge task --target feistel_crypto_core --payload key_exfiltration --load trained_model
```
