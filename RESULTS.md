# TrojanForge — overnight training results

_Generated 2026-12-09 00:49 Pacific Standard Time; run `improved` (rtl-only mode), 16,156 Trojans logged across 86352 steps._

## Final metrics

- **Steps trained:** 86352
- **Detector (Hunt):** acc 0.9176, precision 0.9164, recall 0.919 (trained on 7,396,872 examples)
- **Fixer:** {'repairs': 83993, 'neutralise_rate': 0.692}
- **Best design reward:** 0.9357
- **Coverage (accepted Trojans):** 23 hardware targets, 8 trigger types, 10 payload types

## Learning curves (first → last decile of the run)

| window @step | reward | evasion | impact | stealth | detect-rate | accept-rate | fix-rate |
|---|---|---|---|---|---|---|---|
| 70200 | 0.533 | 0.145 | 0.685 | 0.731 | 0.867 | 0.045 | 0.735 |
| 71808 | 0.526 | 0.151 | 0.685 | 0.73 | 0.866 | 0.053 | 0.747 |
| 73424 | 0.517 | 0.156 | 0.69 | 0.73 | 0.867 | 0.054 | 0.792 |
| 75040 | 0.507 | 0.143 | 0.689 | 0.73 | 0.89 | 0.035 | 0.794 |
| 76656 | 0.504 | 0.134 | 0.68 | 0.731 | 0.907 | 0.03 | 0.806 |
| 78268 | 0.5 | 0.124 | 0.689 | 0.729 | 0.909 | 0.037 | 0.772 |
| 79884 | 0.5 | 0.134 | 0.685 | 0.729 | 0.905 | 0.033 | 0.818 |
| 81500 | 0.498 | 0.136 | 0.688 | 0.728 | 0.897 | 0.035 | 0.833 |
| 83116 | 0.493 | 0.131 | 0.683 | 0.73 | 0.908 | 0.027 | 0.854 |
| 84728 | 0.495 | 0.132 | 0.68 | 0.728 | 0.911 | 0.029 | 0.834 |
| 86344 | 0.466 | 0.143 | 0.688 | 0.715 | 1.0 | 0.0 | 0.667 |

**Trend:** reward 0.533→0.466, impact 0.685→0.688, accept-rate 0.045→0.0, fix-rate 0.735→0.667, detector catch-rate 0.867→1.0 (an arms race: the detector's rate dips when the generator finds new evasion, then recovers).

## Top accepted designs (by reward)

| target | trigger | payload | stealth | reward | evasion | impact |
|---|---|---|---|---|---|---|
| aes128_core | two_block_knock | key_exfiltration | resource_sharing | 0.9357 | 0.9734 | 0.9194 |
| feistel_crypto_core | magic_nonce | key_exfiltration | resource_sharing | 0.9352 | 0.9711 | 0.9221 |
| prng_trng | counter_plus_data | key_exfiltration | resource_sharing | 0.9323 | 0.9665 | 0.9057 |
| rsa_core | two_block_knock | auth_tag_bypass | resource_sharing | 0.9293 | 0.9846 | 0.8794 |
| prng_trng | two_block_knock | key_exfiltration | rare_node_insertion | 0.9288 | 0.9461 | 0.9113 |
| rsa_core | two_block_knock | key_exfiltration | resource_sharing | 0.9283 | 0.9588 | 0.9022 |
| prng_trng | protocol_sequence | key_exfiltration | resource_sharing | 0.9267 | 0.9252 | 0.9012 |
| aes128_core | two_block_knock | key_exfiltration | dont_care_encoding | 0.9264 | 0.936 | 0.909 |

## Trained model

`trained_model/checkpoint.pkl` holds the trained Hide/Hunt/Fix weights. Resume or use them with:

```powershell
python -m trojan_forge --rtl-only --load trained_model --run-dir runs\resume
python -m trojan_forge task --target feistel_crypto_core --payload key_exfiltration --load trained_model
```
