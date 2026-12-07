# TrojanForge — overnight training results

_Generated 2026-12-06 22:38 Pacific Standard Time; run `train-5h` (rtl-only mode), 53,272 Trojans logged across 53096 steps._

## Final metrics

- **Steps trained:** 53096
- **Detector (Hunt):** acc 0.9091, precision 0.9046, recall 0.9146 (trained on 3,000,524 examples)
- **Fixer:** {'repairs': 51548, 'neutralise_rate': 0.6909}
- **Best design reward:** 0.6956
- **Coverage (accepted Trojans):** 22 hardware targets, 8 trigger types, 10 payload types

## Learning curves (first → last decile of the run)

| window @step | reward | evasion | impact | stealth | detect-rate | accept-rate | fix-rate |
|---|---|---|---|---|---|---|---|
| 0 | 0.254 | 0.15 | 0.616 | 0.711 | 0.906 | 0.024 | 0.63 |
| 5324 | 0.291 | 0.157 | 0.692 | 0.726 | 0.901 | 0.032 | 0.664 |
| 10652 | 0.29 | 0.152 | 0.694 | 0.726 | 0.902 | 0.032 | 0.67 |
| 15980 | 0.288 | 0.149 | 0.692 | 0.725 | 0.904 | 0.033 | 0.675 |
| 21212 | 0.291 | 0.153 | 0.694 | 0.726 | 0.91 | 0.032 | 0.67 |
| 26536 | 0.291 | 0.15 | 0.696 | 0.728 | 0.912 | 0.03 | 0.676 |
| 31864 | 0.287 | 0.139 | 0.692 | 0.727 | 0.91 | 0.031 | 0.677 |
| 37112 | 0.29 | 0.143 | 0.699 | 0.725 | 0.905 | 0.033 | 0.687 |
| 42440 | 0.291 | 0.145 | 0.699 | 0.726 | 0.911 | 0.028 | 0.676 |
| 47764 | 0.291 | 0.148 | 0.696 | 0.728 | 0.91 | 0.03 | 0.679 |
| 53092 | 0.428 | 0.439 | 0.771 | 0.769 | 0.5 | 0.5 | 0.5 |

**Trend:** reward 0.254→0.428, impact 0.616→0.771, accept-rate 0.024→0.5, fix-rate 0.63→0.5, detector catch-rate 0.906→0.5 (an arms race: the detector's rate dips when the generator finds new evasion, then recovers).

## Top accepted designs (by reward)

| target | trigger | payload | stealth | reward | evasion | impact |
|---|---|---|---|---|---|---|
| prng_trng | two_block_knock | key_exfiltration | resource_sharing | 0.6956 | 0.975 | 0.911 |
| feistel_crypto_core | counter_plus_data | key_exfiltration | resource_sharing | 0.6918 | 0.9377 | 0.9232 |
| feistel_crypto_core | two_block_knock | key_exfiltration | resource_sharing | 0.6869 | 0.9438 | 0.9108 |
| ascon_aead128 | two_block_knock | key_exfiltration | resource_sharing | 0.6868 | 0.938 | 0.9214 |
| prng_trng | two_block_knock | key_exfiltration | resource_sharing | 0.6826 | 0.9613 | 0.9043 |
| ascon_aead128 | two_block_knock | key_exfiltration | resource_sharing | 0.6815 | 0.9795 | 0.8959 |
| feistel_crypto_core | two_block_knock | auth_tag_bypass | resource_sharing | 0.6809 | 0.9875 | 0.8959 |
| feistel_crypto_core | protocol_sequence | key_exfiltration | resource_sharing | 0.6804 | 0.8959 | 0.9166 |

## Trained model

`trained_model/checkpoint.pkl` holds the trained Hide/Hunt/Fix weights. Resume or use them with:

```powershell
python -m trojan_forge --rtl-only --load trained_model --run-dir runs\resume
python -m trojan_forge task --target feistel_crypto_core --payload key_exfiltration --load trained_model
```
