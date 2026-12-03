# RFQ pricing run output (scripts/run_rfq_pricing.py, 2026-12-02)

Trades pulled 2026-12-02T19:26:59Z to 20:39:12Z. Sign convention: load = premium / realised payout - 1 per side; negative means that side received more than it paid. Taker = the trade API's taker_side (taken to be the RFQ requester). Regenerate with `.venv/bin/python scripts/run_rfq_pricing.py --offline` (needs the raw cache in data/raw/kalshi_rfq/).

KXRFQRAIN: 165,772 settled markets ({'finalized': 165772}), 3,069 traded; listed 2026-12-02T19:25:32Z to 2026-12-02T19:26:11Z
KXRFQRAINHOURS: 105,068 settled markets ({'finalized': 105068}), 1,999 traded; listed 2026-12-02T19:26:12Z to 2026-12-02T19:26:59Z
trades pulled 2026-12-02T19:26:59Z to 2026-12-02T20:39:12Z; 5,068 markets, 8,604 trades
markets whose summed trade counts differ from the API's volume: 0
/Users/jackhasker04/Code/ECE473-Project/scripts/run_rfq_pricing.py:422: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.
  j = t.join(h, how="inner", lsuffix="_t", rsuffix="_h")

**overall**

| section | group | side | weighting | markets | days | contracts | mean_price_yes | yes_rate | load | lo90 | hi90 | share_taker_yes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| overall | both series | yes | contract | 5068 | 14.000 | 739,284.570 | 0.500 | 0.383 | 0.306 | 0.056 | 0.475 |  |
| overall | both series | no | contract | 5068 | 14.000 | 739,284.570 | 0.500 | 0.383 | -0.190 | -0.239 | -0.049 |  |
| overall | both series | taker | contract | 5068 | 14.000 | 739,284.570 | 0.500 | 0.383 | -0.309 | -0.354 | -0.211 | 0.456 |
| overall | both series | yes | market | 5068 | 14.000 | 739,284.570 | 0.501 | 0.477 | 0.052 | -0.069 | 0.228 |  |
| overall | both series | no | market | 5068 | 14.000 | 739,284.570 | 0.501 | 0.477 | -0.048 | -0.155 | 0.082 |  |
| overall | KXRFQRAIN | yes | contract | 3069 | 14.000 | 395,721.270 | 0.579 | 0.388 | 0.490 | 0.070 | 0.743 |  |
| overall | KXRFQRAIN | no | contract | 3069 | 14.000 | 395,721.270 | 0.579 | 0.388 | -0.311 | -0.388 | -0.068 |  |
| overall | KXRFQRAIN | taker | contract | 3069 | 14.000 | 395,721.270 | 0.579 | 0.388 | -0.447 | -0.503 | -0.289 | 0.281 |
| overall | KXRFQRAIN | yes | market | 3069 | 14.000 | 395,721.270 | 0.497 | 0.449 | 0.106 | -0.072 | 0.359 |  |
| overall | KXRFQRAIN | no | market | 3069 | 14.000 | 395,721.270 | 0.497 | 0.449 | -0.086 | -0.212 | 0.079 |  |
| overall | KXRFQRAINHOURS | yes | contract | 1999 | 12.000 | 343,563.300 | 0.410 | 0.377 | 0.087 | -0.013 | 0.220 |  |
| overall | KXRFQRAINHOURS | no | contract | 1999 | 12.000 | 343,563.300 | 0.410 | 0.377 | -0.053 | -0.101 | 0.012 |  |
| overall | KXRFQRAINHOURS | taker | contract | 1999 | 12.000 | 343,563.300 | 0.410 | 0.377 | -0.057 | -0.159 | 0.031 | 0.659 |
| overall | KXRFQRAINHOURS | yes | market | 1999 | 12.000 | 343,563.300 | 0.509 | 0.519 | -0.019 | -0.081 | 0.065 |  |
| overall | KXRFQRAINHOURS | no | market | 1999 | 12.000 | 343,563.300 | 0.509 | 0.519 | 0.021 | -0.057 | 0.102 |  |

**overall, trades before the window opened**

| section | group | side | weighting | markets | days | contracts | mean_price_yes | yes_rate | load | lo90 | hi90 | share_taker_yes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| overall, trades before the window opened | both series | yes | contract | 5064 | 13.000 | 739,067.570 | 0.500 | 0.383 | 0.306 | 0.076 | 0.471 |  |
| overall, trades before the window opened | both series | no | contract | 5064 | 13.000 | 739,067.570 | 0.500 | 0.383 | -0.190 | -0.238 | -0.068 |  |
| overall, trades before the window opened | both series | taker | contract | 5064 | 13.000 | 739,067.570 | 0.500 | 0.383 | -0.309 | -0.356 | -0.215 | 0.456 |
| overall, trades before the window opened | KXRFQRAIN | yes | contract | 3066 | 13.000 | 395,604.270 | 0.579 | 0.388 | 0.490 | 0.113 | 0.737 |  |
| overall, trades before the window opened | KXRFQRAIN | no | contract | 3066 | 13.000 | 395,604.270 | 0.579 | 0.388 | -0.311 | -0.385 | -0.105 |  |
| overall, trades before the window opened | KXRFQRAIN | taker | contract | 3066 | 13.000 | 395,604.270 | 0.579 | 0.388 | -0.447 | -0.506 | -0.297 | 0.281 |
| overall, trades before the window opened | KXRFQRAINHOURS | yes | contract | 1998 | 12.000 | 343,463.300 | 0.410 | 0.377 | 0.087 | -0.013 | 0.220 |  |
| overall, trades before the window opened | KXRFQRAINHOURS | no | contract | 1998 | 12.000 | 343,463.300 | 0.410 | 0.377 | -0.053 | -0.101 | 0.012 |  |
| overall, trades before the window opened | KXRFQRAINHOURS | taker | contract | 1998 | 12.000 | 343,463.300 | 0.410 | 0.377 | -0.057 | -0.159 | 0.031 | 0.659 |

**by strike class**

| section | group | side | weighting | markets | days | contracts | mean_price_yes | yes_rate | load | lo90 | hi90 | share_taker_yes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| by strike class | KXRFQRAIN: above 0 (any rain) | yes | contract | 2425 | 13.000 | 337,452.270 | 0.601 | 0.365 | 0.648 | 0.137 | 0.996 |  |
| by strike class | KXRFQRAIN: above 0 (any rain) | no | contract | 2425 | 13.000 | 337,452.270 | 0.601 | 0.365 | -0.372 | -0.463 | -0.120 |  |
| by strike class | KXRFQRAIN: above 0 (any rain) | taker | contract | 2425 | 13.000 | 337,452.270 | 0.601 | 0.365 | -0.419 | -0.481 | -0.287 | 0.236 |
| by strike class | KXRFQRAIN: above 0 (any rain) | yes | market | 2425 | 13.000 | 337,452.270 | 0.512 | 0.485 | 0.055 | -0.083 | 0.262 |  |
| by strike class | KXRFQRAIN: above 0 (any rain) | no | market | 2425 | 13.000 | 337,452.270 | 0.512 | 0.485 | -0.052 | -0.198 | 0.093 |  |
| by strike class | KXRFQRAIN: above a positive in strike | yes | contract | 505 | 12.000 | 49,522.000 | 0.448 | 0.533 | -0.158 | -0.550 | 0.523 |  |
| by strike class | KXRFQRAIN: above a positive in strike | no | contract | 505 | 12.000 | 49,522.000 | 0.448 | 0.533 | 0.180 | -0.268 | 2.196 |  |
| by strike class | KXRFQRAIN: above a positive in strike | taker | contract | 505 | 12.000 | 49,522.000 | 0.448 | 0.533 | -0.601 | -0.650 | -0.281 | 0.561 |
| by strike class | KXRFQRAIN: above a positive in strike | yes | market | 505 | 12.000 | 49,522.000 | 0.417 | 0.311 | 0.342 | -0.235 | 1.294 |  |
| by strike class | KXRFQRAIN: above a positive in strike | no | market | 505 | 12.000 | 49,522.000 | 0.417 | 0.311 | -0.154 | -0.273 | 0.319 |  |
| by strike class | KXRFQRAIN: below a strike (dry pays) | yes | contract | 57 | 9.000 | 4,979.000 | 0.355 | 0.782 | -0.546 | -0.712 | -0.160 |  |
| by strike class | KXRFQRAIN: below a strike (dry pays) | no | contract | 57 | 9.000 | 4,979.000 | 0.355 | 0.782 | 1.954 | 0.229 | 3.748 |  |
| by strike class | KXRFQRAIN: below a strike (dry pays) | taker | contract | 57 | 9.000 | 4,979.000 | 0.355 | 0.782 | -0.475 | -0.712 | 0.273 | 0.723 |
| by strike class | KXRFQRAIN: below a strike (dry pays) | yes | market | 57 | 9.000 | 4,979.000 | 0.465 | 0.667 | -0.303 | -0.441 | -0.061 |  |
| by strike class | KXRFQRAIN: below a strike (dry pays) | no | market | 57 | 9.000 | 4,979.000 | 0.465 | 0.667 | 0.606 | 0.067 | 1.296 |  |
| by strike class | KXRFQRAIN: between | yes | contract | 82 | 2.000 | 3,768.000 | 0.563 | 0.065 | 7.691 | -0.900 | 7.871 |  |
| by strike class | KXRFQRAIN: between | no | contract | 82 | 2.000 | 3,768.000 | 0.563 | 0.065 | -0.533 | -0.534 | -0.533 |  |
| by strike class | KXRFQRAIN: between | taker | contract | 82 | 2.000 | 3,768.000 | 0.563 | 0.065 | -0.534 | -0.900 | -0.534 | 0.001 |
| by strike class | KXRFQRAIN: between | yes | market | 82 | 2.000 | 3,768.000 | 0.551 | 0.073 | 6.529 | -0.900 | 8.015 |  |
| by strike class | KXRFQRAIN: between | no | market | 82 | 2.000 | 3,768.000 | 0.551 | 0.073 | -0.515 | -0.527 | -0.515 |  |
| by strike class | KXRFQRAINHOURS: above 0 (any rain) | yes | contract | 1761 | 11.000 | 282,382.300 | 0.449 | 0.412 | 0.089 | -0.007 | 0.177 |  |
| by strike class | KXRFQRAINHOURS: above 0 (any rain) | no | contract | 1761 | 11.000 | 282,382.300 | 0.449 | 0.412 | -0.062 | -0.118 | 0.006 |  |
| by strike class | KXRFQRAINHOURS: above 0 (any rain) | taker | contract | 1761 | 11.000 | 282,382.300 | 0.449 | 0.412 | 0.017 | -0.141 | 0.129 | 0.752 |
| by strike class | KXRFQRAINHOURS: above 0 (any rain) | yes | market | 1761 | 11.000 | 282,382.300 | 0.530 | 0.534 | -0.009 | -0.085 | 0.092 |  |
| by strike class | KXRFQRAINHOURS: above 0 (any rain) | no | market | 1761 | 11.000 | 282,382.300 | 0.530 | 0.534 | 0.010 | -0.091 | 0.112 |  |
| by strike class | KXRFQRAINHOURS: above a positive h strike | yes | contract | 99 | 11.000 | 44,829.000 | 0.178 | 0.044 | 3.020 | -0.092 | 15.931 |  |
| by strike class | KXRFQRAINHOURS: above a positive h strike | no | contract | 99 | 11.000 | 44,829.000 | 0.178 | 0.044 | -0.140 | -0.358 | 0.088 |  |
| by strike class | KXRFQRAINHOURS: above a positive h strike | taker | contract | 99 | 11.000 | 44,829.000 | 0.178 | 0.044 | -0.144 | -0.387 | 0.019 | 0.012 |
| by strike class | KXRFQRAINHOURS: above a positive h strike | yes | market | 99 | 11.000 | 44,829.000 | 0.369 | 0.212 | 0.738 | -0.034 | 2.482 |  |
| by strike class | KXRFQRAINHOURS: above a positive h strike | no | market | 99 | 11.000 | 44,829.000 | 0.369 | 0.212 | -0.199 | -0.338 | 0.023 |  |
| by strike class | KXRFQRAINHOURS: below a strike (dry pays) | yes | contract | 139 | 9.000 | 16,352.000 | 0.372 | 0.681 | -0.453 | -0.631 | -0.155 |  |
| by strike class | KXRFQRAINHOURS: below a strike (dry pays) | no | contract | 139 | 9.000 | 16,352.000 | 0.372 | 0.681 | 0.967 | 0.163 | 2.687 |  |
| by strike class | KXRFQRAINHOURS: below a strike (dry pays) | taker | contract | 139 | 9.000 | 16,352.000 | 0.372 | 0.681 | -0.420 | -0.631 | -0.067 | 0.831 |
| by strike class | KXRFQRAINHOURS: below a strike (dry pays) | yes | market | 139 | 9.000 | 16,352.000 | 0.346 | 0.540 | -0.359 | -0.547 | -0.131 |  |
| by strike class | KXRFQRAINHOURS: below a strike (dry pays) | no | market | 139 | 9.000 | 16,352.000 | 0.346 | 0.540 | 0.421 | 0.102 | 1.308 |  |

**by window length**

| section | group | side | weighting | markets | days | contracts | mean_price_yes | yes_rate | load | lo90 | hi90 | share_taker_yes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| by window length | KXRFQRAIN: 1 to 5 h | yes | contract | 284 | 13.000 | 40,416.820 | 0.454 | 0.535 | -0.152 | -0.660 | 0.424 |  |
| by window length | KXRFQRAIN: 1 to 5 h | no | contract | 284 | 13.000 | 40,416.820 | 0.454 | 0.535 | 0.175 | -0.248 | 4.487 |  |
| by window length | KXRFQRAIN: 1 to 5 h | taker | contract | 284 | 13.000 | 40,416.820 | 0.454 | 0.535 | -0.623 | -0.675 | -0.097 | 0.540 |
| by window length | KXRFQRAIN: 1 to 5 h | yes | market | 284 | 13.000 | 40,416.820 | 0.515 | 0.299 | 0.720 | -0.152 | 2.135 |  |
| by window length | KXRFQRAIN: 1 to 5 h | no | market | 284 | 13.000 | 40,416.820 | 0.515 | 0.299 | -0.307 | -0.465 | 0.152 |  |
| by window length | KXRFQRAIN: 6 to 11 h | yes | contract | 447 | 12.000 | 35,175.150 | 0.459 | 0.385 | 0.193 | -0.193 | 0.759 |  |
| by window length | KXRFQRAIN: 6 to 11 h | no | contract | 447 | 12.000 | 35,175.150 | 0.459 | 0.385 | -0.121 | -0.266 | 0.294 |  |
| by window length | KXRFQRAIN: 6 to 11 h | taker | contract | 447 | 12.000 | 35,175.150 | 0.459 | 0.385 | -0.125 | -0.170 | -0.058 | 0.291 |
| by window length | KXRFQRAIN: 6 to 11 h | yes | market | 447 | 12.000 | 35,175.150 | 0.459 | 0.362 | 0.266 | -0.064 | 0.937 |  |
| by window length | KXRFQRAIN: 6 to 11 h | no | market | 447 | 12.000 | 35,175.150 | 0.459 | 0.362 | -0.151 | -0.289 | 0.061 |  |
| by window length | KXRFQRAIN: 12 to 23 h | yes | contract | 374 | 12.000 | 75,795.220 | 0.636 | 0.233 | 1.727 | 0.770 | 2.400 |  |
| by window length | KXRFQRAIN: 12 to 23 h | no | contract | 374 | 12.000 | 75,795.220 | 0.636 | 0.233 | -0.526 | -0.570 | -0.371 |  |
| by window length | KXRFQRAIN: 12 to 23 h | taker | contract | 374 | 12.000 | 75,795.220 | 0.636 | 0.233 | -0.532 | -0.586 | -0.344 | 0.116 |
| by window length | KXRFQRAIN: 12 to 23 h | yes | market | 374 | 12.000 | 75,795.220 | 0.570 | 0.372 | 0.535 | 0.282 | 0.900 |  |
| by window length | KXRFQRAIN: 12 to 23 h | no | market | 374 | 12.000 | 75,795.220 | 0.570 | 0.372 | -0.316 | -0.415 | -0.206 |  |
| by window length | KXRFQRAIN: 24 h or more | yes | contract | 1964 | 11.000 | 244,334.080 | 0.599 | 0.413 | 0.451 | -0.023 | 0.775 |  |
| by window length | KXRFQRAIN: 24 h or more | no | contract | 1964 | 11.000 | 244,334.080 | 0.599 | 0.413 | -0.317 | -0.420 | 0.027 |  |
| by window length | KXRFQRAIN: 24 h or more | taker | contract | 1964 | 11.000 | 244,334.080 | 0.599 | 0.413 | -0.421 | -0.470 | -0.296 | 0.287 |
| by window length | KXRFQRAIN: 24 h or more | yes | market | 1964 | 11.000 | 244,334.080 | 0.489 | 0.505 | -0.033 | -0.187 | 0.195 |  |
| by window length | KXRFQRAIN: 24 h or more | no | market | 1964 | 11.000 | 244,334.080 | 0.489 | 0.505 | 0.033 | -0.133 | 0.290 |  |
| by window length | KXRFQRAINHOURS: 1 to 5 h | yes | contract | 128 | 10.000 | 13,839.000 | 0.310 | 0.568 | -0.455 | -0.625 | 0.139 |  |
| by window length | KXRFQRAINHOURS: 1 to 5 h | no | contract | 128 | 10.000 | 13,839.000 | 0.310 | 0.568 | 0.598 | -0.053 | 1.588 |  |
| by window length | KXRFQRAINHOURS: 1 to 5 h | taker | contract | 128 | 10.000 | 13,839.000 | 0.310 | 0.568 | -0.417 | -0.605 | -0.135 | 0.553 |
| by window length | KXRFQRAINHOURS: 1 to 5 h | yes | market | 128 | 10.000 | 13,839.000 | 0.390 | 0.484 | -0.195 | -0.374 | 0.082 |  |
| by window length | KXRFQRAINHOURS: 1 to 5 h | no | market | 128 | 10.000 | 13,839.000 | 0.390 | 0.484 | 0.183 | -0.051 | 0.421 |  |
| by window length | KXRFQRAINHOURS: 6 to 11 h | yes | contract | 210 | 11.000 | 43,453.300 | 0.291 | 0.238 | 0.221 | -0.290 | 1.003 |  |
| by window length | KXRFQRAINHOURS: 6 to 11 h | no | contract | 210 | 11.000 | 43,453.300 | 0.291 | 0.238 | -0.069 | -0.128 | 0.585 |  |
| by window length | KXRFQRAINHOURS: 6 to 11 h | taker | contract | 210 | 11.000 | 43,453.300 | 0.291 | 0.238 | -0.185 | -0.283 | -0.065 | 0.182 |
| by window length | KXRFQRAINHOURS: 6 to 11 h | yes | market | 210 | 11.000 | 43,453.300 | 0.462 | 0.424 | 0.090 | -0.137 | 0.551 |  |
| by window length | KXRFQRAINHOURS: 6 to 11 h | no | market | 210 | 11.000 | 43,453.300 | 0.462 | 0.424 | -0.066 | -0.224 | 0.171 |  |
| by window length | KXRFQRAINHOURS: 12 to 23 h | yes | contract | 270 | 12.000 | 81,967.000 | 0.370 | 0.209 | 0.766 | 0.391 | 1.139 |  |
| by window length | KXRFQRAINHOURS: 12 to 23 h | no | contract | 270 | 12.000 | 81,967.000 | 0.370 | 0.209 | -0.203 | -0.231 | -0.171 |  |
| by window length | KXRFQRAINHOURS: 12 to 23 h | taker | contract | 270 | 12.000 | 81,967.000 | 0.370 | 0.209 | 0.289 | -0.034 | 0.609 | 0.765 |
| by window length | KXRFQRAINHOURS: 12 to 23 h | yes | market | 270 | 12.000 | 81,967.000 | 0.443 | 0.363 | 0.220 | 0.048 | 0.495 |  |
| by window length | KXRFQRAINHOURS: 12 to 23 h | no | market | 270 | 12.000 | 81,967.000 | 0.443 | 0.363 | -0.125 | -0.203 | -0.035 |  |
| by window length | KXRFQRAINHOURS: 24 h or more | yes | contract | 1391 | 11.000 | 204,304.000 | 0.458 | 0.461 | -0.006 | -0.112 | 0.107 |  |
| by window length | KXRFQRAINHOURS: 24 h or more | no | contract | 1391 | 11.000 | 204,304.000 | 0.458 | 0.461 | 0.005 | -0.079 | 0.136 |  |
| by window length | KXRFQRAINHOURS: 24 h or more | taker | contract | 1391 | 11.000 | 204,304.000 | 0.458 | 0.461 | -0.077 | -0.200 | 0.044 | 0.725 |
| by window length | KXRFQRAINHOURS: 24 h or more | yes | market | 1391 | 11.000 | 204,304.000 | 0.540 | 0.566 | -0.047 | -0.120 | 0.047 |  |
| by window length | KXRFQRAINHOURS: 24 h or more | no | market | 1391 | 11.000 | 204,304.000 | 0.540 | 0.566 | 0.062 | -0.050 | 0.194 |  |

**by lead time (trade to window start)**

| section | group | side | weighting | markets | days | contracts | mean_price_yes | yes_rate | load | lo90 | hi90 | share_taker_yes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| by lead time (trade to window start) | both series: after the window opened | yes | contract | 4 | 3.000 | 217.000 | 0.404 | 0.032 | 11.516 | -0.270 | 23.159 |  |
| by lead time (trade to window start) | both series: after the window opened | no | contract | 4 | 3.000 | 217.000 | 0.404 | 0.032 | -0.384 | -0.405 | 0.328 |  |
| by lead time (trade to window start) | both series: after the window opened | taker | contract | 4 | 3.000 | 217.000 | 0.404 | 0.032 | -0.555 | -0.578 | -0.127 | 0.539 |
| by lead time (trade to window start) | both series: 0 to 6 h before | yes | contract | 261 | 11.000 | 124,089.790 | 0.527 | 0.282 | 0.870 | -0.284 | 1.045 |  |
| by lead time (trade to window start) | both series: 0 to 6 h before | no | contract | 261 | 11.000 | 124,089.790 | 0.527 | 0.282 | -0.341 | -0.358 | 0.902 |  |
| by lead time (trade to window start) | both series: 0 to 6 h before | taker | contract | 261 | 11.000 | 124,089.790 | 0.527 | 0.282 | -0.360 | -0.417 | -0.257 | 0.492 |
| by lead time (trade to window start) | both series: 6 to 24 h before | yes | contract | 3103 | 13.000 | 425,614.320 | 0.489 | 0.374 | 0.310 | -0.032 | 0.515 |  |
| by lead time (trade to window start) | both series: 6 to 24 h before | no | contract | 3103 | 13.000 | 425,614.320 | 0.489 | 0.374 | -0.185 | -0.251 | 0.029 |  |
| by lead time (trade to window start) | both series: 6 to 24 h before | taker | contract | 3103 | 13.000 | 425,614.320 | 0.489 | 0.374 | -0.325 | -0.380 | -0.158 | 0.446 |
| by lead time (trade to window start) | both series: 1 to 3 days before | yes | contract | 1444 | 12.000 | 136,424.760 | 0.453 | 0.381 | 0.191 | -0.024 | 0.494 |  |
| by lead time (trade to window start) | both series: 1 to 3 days before | no | contract | 1444 | 12.000 | 136,424.760 | 0.453 | 0.381 | -0.117 | -0.198 | 0.022 |  |
| by lead time (trade to window start) | both series: 1 to 3 days before | taker | contract | 1444 | 12.000 | 136,424.760 | 0.453 | 0.381 | -0.236 | -0.306 | -0.178 | 0.420 |
| by lead time (trade to window start) | both series: over 3 days before | yes | contract | 455 | 8.000 | 52,938.700 | 0.644 | 0.703 | -0.084 | -0.273 | 0.541 |  |
| by lead time (trade to window start) | both series: over 3 days before | no | contract | 455 | 8.000 | 52,938.700 | 0.644 | 0.703 | 0.199 | -0.367 | 3.036 |  |
| by lead time (trade to window start) | both series: over 3 days before | taker | contract | 455 | 8.000 | 52,938.700 | 0.644 | 0.703 | -0.262 | -0.296 | -0.212 | 0.555 |

**calibration**

| group | bucket | markets | days | contracts | mean_price_yes | yes_rate | lo90 | hi90 | wilson_lo90 | wilson_hi90 | contract_weighted_price | contract_weighted_yes_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| both series | [0.0, 0.1) | 59 | 11.000 | 9,978.830 | 0.076 | 0.186 | 0.113 | 0.286 | 0.117 | 0.283 | 0.086 | 0.147 |
| both series | [0.1, 0.2) | 412 | 13.000 | 67,896.930 | 0.144 | 0.163 | 0.112 | 0.252 | 0.135 | 0.195 | 0.146 | 0.108 |
| both series | [0.2, 0.3) | 517 | 13.000 | 86,823.130 | 0.247 | 0.294 | 0.234 | 0.360 | 0.262 | 0.328 | 0.254 | 0.263 |
| both series | [0.3, 0.4) | 741 | 12.000 | 98,069.990 | 0.345 | 0.409 | 0.333 | 0.468 | 0.380 | 0.439 | 0.351 | 0.390 |
| both series | [0.4, 0.5) | 739 | 12.000 | 95,033.990 | 0.447 | 0.442 | 0.376 | 0.494 | 0.413 | 0.473 | 0.447 | 0.345 |
| both series | [0.5, 0.6) | 809 | 12.000 | 111,714.980 | 0.546 | 0.574 | 0.470 | 0.656 | 0.545 | 0.602 | 0.552 | 0.436 |
| both series | [0.6, 0.7) | 755 | 12.000 | 115,827.140 | 0.648 | 0.513 | 0.372 | 0.660 | 0.483 | 0.542 | 0.647 | 0.406 |
| both series | [0.7, 0.8) | 517 | 12.000 | 81,521.660 | 0.741 | 0.704 | 0.619 | 0.769 | 0.670 | 0.736 | 0.747 | 0.498 |
| both series | [0.8, 0.9) | 340 | 10.000 | 55,704.450 | 0.839 | 0.712 | 0.624 | 0.810 | 0.670 | 0.750 | 0.843 | 0.606 |
| both series | [0.9, 1.0) | 179 | 10.000 | 16,713.470 | 0.922 | 0.547 | 0.304 | 0.698 | 0.486 | 0.608 | 0.929 | 0.626 |
| KXRFQRAIN | [0.0, 0.1) | 37 | 10.000 | 2,055.830 | 0.073 | 0.162 | 0.100 | 0.220 | 0.086 | 0.284 | 0.077 | 0.472 |
| KXRFQRAIN | [0.1, 0.2) | 268 | 13.000 | 9,984.930 | 0.143 | 0.164 | 0.093 | 0.352 | 0.130 | 0.205 | 0.153 | 0.356 |
| KXRFQRAIN | [0.2, 0.3) | 311 | 12.000 | 26,711.130 | 0.246 | 0.286 | 0.204 | 0.386 | 0.246 | 0.330 | 0.252 | 0.515 |
| KXRFQRAIN | [0.3, 0.4) | 432 | 12.000 | 39,906.990 | 0.343 | 0.435 | 0.332 | 0.510 | 0.396 | 0.475 | 0.346 | 0.445 |
| KXRFQRAIN | [0.4, 0.5) | 423 | 11.000 | 43,511.990 | 0.450 | 0.442 | 0.343 | 0.510 | 0.403 | 0.482 | 0.451 | 0.254 |
| KXRFQRAIN | [0.5, 0.6) | 509 | 12.000 | 72,658.980 | 0.545 | 0.554 | 0.431 | 0.647 | 0.518 | 0.590 | 0.555 | 0.351 |
| KXRFQRAIN | [0.6, 0.7) | 516 | 11.000 | 88,605.140 | 0.648 | 0.432 | 0.295 | 0.635 | 0.397 | 0.468 | 0.648 | 0.308 |
| KXRFQRAIN | [0.7, 0.8) | 306 | 11.000 | 63,844.360 | 0.738 | 0.696 | 0.589 | 0.795 | 0.651 | 0.737 | 0.748 | 0.429 |
| KXRFQRAIN | [0.8, 0.9) | 186 | 9.000 | 41,544.450 | 0.842 | 0.629 | 0.557 | 0.752 | 0.569 | 0.685 | 0.846 | 0.540 |
| KXRFQRAIN | [0.9, 1.0) | 81 | 10.000 | 6,897.470 | 0.914 | 0.358 | 0.156 | 0.543 | 0.276 | 0.449 | 0.925 | 0.572 |
| KXRFQRAINHOURS | [0.0, 0.1) | 22 | 6.000 | 7,923.000 | 0.082 | 0.227 | 0.038 | 0.500 | 0.115 | 0.399 | 0.089 | 0.063 |
| KXRFQRAINHOURS | [0.1, 0.2) | 144 | 11.000 | 57,912.000 | 0.147 | 0.160 | 0.085 | 0.266 | 0.116 | 0.216 | 0.144 | 0.065 |
| KXRFQRAINHOURS | [0.2, 0.3) | 206 | 12.000 | 60,112.000 | 0.249 | 0.306 | 0.221 | 0.396 | 0.256 | 0.361 | 0.255 | 0.150 |
| KXRFQRAINHOURS | [0.3, 0.4) | 309 | 11.000 | 58,163.000 | 0.347 | 0.372 | 0.297 | 0.433 | 0.328 | 0.418 | 0.354 | 0.352 |
| KXRFQRAINHOURS | [0.4, 0.5) | 316 | 11.000 | 51,522.000 | 0.443 | 0.443 | 0.371 | 0.504 | 0.398 | 0.489 | 0.443 | 0.422 |
| KXRFQRAINHOURS | [0.5, 0.6) | 300 | 11.000 | 39,056.000 | 0.546 | 0.607 | 0.507 | 0.691 | 0.560 | 0.652 | 0.545 | 0.594 |
| KXRFQRAINHOURS | [0.6, 0.7) | 239 | 12.000 | 27,222.000 | 0.649 | 0.686 | 0.591 | 0.773 | 0.635 | 0.733 | 0.645 | 0.725 |
| KXRFQRAINHOURS | [0.7, 0.8) | 211 | 11.000 | 17,677.300 | 0.745 | 0.716 | 0.636 | 0.798 | 0.662 | 0.764 | 0.745 | 0.746 |
| KXRFQRAINHOURS | [0.8, 0.9) | 154 | 8.000 | 14,160.000 | 0.835 | 0.812 | 0.643 | 0.929 | 0.755 | 0.858 | 0.835 | 0.800 |
| KXRFQRAINHOURS | [0.9, 1.0) | 98 | 5.000 | 9,816.000 | 0.929 | 0.704 | 0.397 | 0.930 | 0.624 | 0.774 | 0.932 | 0.663 |

**climatology**

| group | bucket | side | markets | days | yes_rate | lo90 | hi90 |
|---|---|---|---|---|---|---|---|
| all 28 points | Nov | any rain (>= 0.005 in) | 5040 | 180.000 | 0.194 | 0.170 | 0.217 |
| all 28 points | Nov | >= 0.01 in | 5040 | 180.000 | 0.194 | 0.170 | 0.217 |
| all 28 points | Nov | >= 0.10 in | 5040 | 180.000 | 0.111 | 0.093 | 0.130 |
| site ABQ | Nov | any rain (>= 0.005 in) | 540 | 180.000 | 0.104 | 0.070 | 0.141 |
| site ABQ | Nov | >= 0.01 in | 540 | 180.000 | 0.104 | 0.070 | 0.141 |
| site ABQ | Nov | >= 0.10 in | 540 | 180.000 | 0.057 | 0.035 | 0.083 |
| site DEN | Nov | any rain (>= 0.005 in) | 540 | 180.000 | 0.180 | 0.139 | 0.220 |
| site DEN | Nov | >= 0.01 in | 540 | 180.000 | 0.180 | 0.139 | 0.220 |
| site DEN | Nov | >= 0.10 in | 540 | 180.000 | 0.056 | 0.031 | 0.080 |
| site DFW | Nov | any rain (>= 0.005 in) | 720 | 180.000 | 0.185 | 0.142 | 0.225 |
| site DFW | Nov | >= 0.01 in | 720 | 180.000 | 0.185 | 0.142 | 0.225 |
| site DFW | Nov | >= 0.10 in | 720 | 180.000 | 0.118 | 0.081 | 0.158 |
| site NYC | Nov | any rain (>= 0.005 in) | 180 | 180.000 | 0.289 | 0.239 | 0.350 |
| site NYC | Nov | >= 0.01 in | 180 | 180.000 | 0.283 | 0.233 | 0.344 |
| site NYC | Nov | >= 0.10 in | 180 | 180.000 | 0.144 | 0.106 | 0.189 |
| site OKC | Nov | any rain (>= 0.005 in) | 720 | 180.000 | 0.147 | 0.106 | 0.192 |
| site OKC | Nov | >= 0.01 in | 720 | 180.000 | 0.147 | 0.106 | 0.192 |
| site OKC | Nov | >= 0.10 in | 720 | 180.000 | 0.101 | 0.065 | 0.143 |
| site ORD | Nov | any rain (>= 0.005 in) | 360 | 180.000 | 0.275 | 0.225 | 0.331 |
| site ORD | Nov | >= 0.01 in | 360 | 180.000 | 0.272 | 0.225 | 0.328 |
| site ORD | Nov | >= 0.10 in | 360 | 180.000 | 0.164 | 0.119 | 0.208 |
| site SAT | Nov | any rain (>= 0.005 in) | 540 | 180.000 | 0.185 | 0.143 | 0.226 |
| site SAT | Nov | >= 0.01 in | 540 | 180.000 | 0.185 | 0.143 | 0.226 |
| site SAT | Nov | >= 0.10 in | 540 | 180.000 | 0.098 | 0.069 | 0.131 |
| site SGF | Nov | any rain (>= 0.005 in) | 720 | 180.000 | 0.226 | 0.178 | 0.275 |
| site SGF | Nov | >= 0.01 in | 720 | 180.000 | 0.226 | 0.178 | 0.275 |
| site SGF | Nov | >= 0.10 in | 720 | 180.000 | 0.167 | 0.122 | 0.206 |
| site TPA | Nov | any rain (>= 0.005 in) | 720 | 180.000 | 0.239 | 0.188 | 0.285 |
| site TPA | Nov | >= 0.01 in | 720 | 180.000 | 0.239 | 0.188 | 0.285 |
| site TPA | Nov | >= 0.10 in | 720 | 180.000 | 0.113 | 0.079 | 0.147 |
| all 28 points | Dec | any rain (>= 0.005 in) | 5208 | 186.000 | 0.175 | 0.156 | 0.197 |
| all 28 points | Dec | >= 0.01 in | 5208 | 186.000 | 0.175 | 0.156 | 0.197 |
| all 28 points | Dec | >= 0.10 in | 5208 | 186.000 | 0.092 | 0.081 | 0.108 |
| site ABQ | Dec | any rain (>= 0.005 in) | 558 | 186.000 | 0.086 | 0.057 | 0.118 |
| site ABQ | Dec | >= 0.01 in | 558 | 186.000 | 0.082 | 0.055 | 0.113 |
| site ABQ | Dec | >= 0.10 in | 558 | 186.000 | 0.039 | 0.020 | 0.063 |
| site DEN | Dec | any rain (>= 0.005 in) | 558 | 186.000 | 0.152 | 0.111 | 0.192 |
| site DEN | Dec | >= 0.01 in | 558 | 186.000 | 0.152 | 0.111 | 0.192 |
| site DEN | Dec | >= 0.10 in | 558 | 186.000 | 0.054 | 0.029 | 0.082 |
| site DFW | Dec | any rain (>= 0.005 in) | 744 | 186.000 | 0.200 | 0.156 | 0.246 |
| site DFW | Dec | >= 0.01 in | 744 | 186.000 | 0.200 | 0.156 | 0.246 |
| site DFW | Dec | >= 0.10 in | 744 | 186.000 | 0.090 | 0.059 | 0.126 |
| site NYC | Dec | any rain (>= 0.005 in) | 186 | 186.000 | 0.376 | 0.323 | 0.430 |
| site NYC | Dec | >= 0.01 in | 186 | 186.000 | 0.376 | 0.323 | 0.430 |
| site NYC | Dec | >= 0.10 in | 186 | 186.000 | 0.253 | 0.204 | 0.301 |
| site OKC | Dec | any rain (>= 0.005 in) | 744 | 186.000 | 0.121 | 0.086 | 0.160 |
| site OKC | Dec | >= 0.01 in | 744 | 186.000 | 0.121 | 0.086 | 0.160 |
| site OKC | Dec | >= 0.10 in | 744 | 186.000 | 0.074 | 0.046 | 0.108 |
| site ORD | Dec | any rain (>= 0.005 in) | 372 | 186.000 | 0.282 | 0.237 | 0.339 |
| site ORD | Dec | >= 0.01 in | 372 | 186.000 | 0.282 | 0.237 | 0.339 |
| site ORD | Dec | >= 0.10 in | 372 | 186.000 | 0.188 | 0.148 | 0.237 |
| site SAT | Dec | any rain (>= 0.005 in) | 558 | 186.000 | 0.133 | 0.095 | 0.169 |
| site SAT | Dec | >= 0.01 in | 558 | 186.000 | 0.133 | 0.095 | 0.169 |
| site SAT | Dec | >= 0.10 in | 558 | 186.000 | 0.048 | 0.029 | 0.070 |
| site SGF | Dec | any rain (>= 0.005 in) | 744 | 186.000 | 0.198 | 0.150 | 0.247 |
| site SGF | Dec | >= 0.01 in | 744 | 186.000 | 0.198 | 0.150 | 0.247 |
| site SGF | Dec | >= 0.10 in | 744 | 186.000 | 0.098 | 0.065 | 0.130 |
| site TPA | Dec | any rain (>= 0.005 in) | 744 | 186.000 | 0.196 | 0.153 | 0.245 |
| site TPA | Dec | >= 0.01 in | 744 | 186.000 | 0.196 | 0.153 | 0.245 |
| site TPA | Dec | >= 0.10 in | 744 | 186.000 | 0.121 | 0.083 | 0.157 |

**brier**

| group | markets | days | mean_price_yes | yes_rate | brier_makers | brier_climatology | brier_sample_base_rate | climatology_price | skill_vs_climatology | lo90 | hi90 | skill_vs_sample_base_rate | skill_vs_sample_base_rate_lo90 | skill_vs_sample_base_rate_hi90 | share_priced_below_0.10_or_above_0.90 | price_sd |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KXRFQRAIN: above 0, 24 h or more | 1522 | 10.000 | 0.514 | 0.559 | 0.237 | 0.380 | 0.247 | 0.194 | 0.375 | 0.254 | 0.454 | 0.037 | -0.041 | 0.103 | 0.019 | 0.198 |
| KXRFQRAIN: above 0, all windows (constant = 24 h Nov rate) | 2425 | 13.000 | 0.512 | 0.485 | 0.247 | 0.335 | 0.250 | 0.194 | 0.263 | 0.144 | 0.346 | 0.013 | -0.059 | 0.064 | 0.023 | 0.203 |

**sister-class pairs and concentration**

| side | markets | outcome_agreement | median_gap | mean_abs_gap | contracts | share_of_all_contracts | share_equal_size_legs | cheap_side_cost | cheap_side_payout | cheap_side_return | load_yes | load_no |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pairs: total above 0 vs hours above 0 | 1207 | 0.996 | -0.068 | 0.192 |  |  |  |  |  |  |  |  |
| pairs priced more than 0.30 apart | 251 |  |  |  | 193,764.070 | 0.262 | 0.920 | 59,604.794 | 95,834.000 | 0.608 |  |  |
| largest 1% of markets | 50 |  |  |  |  | 0.174 |  |  |  |  |  |  |
| contract-weighted load, all markets | 5068 |  |  |  |  |  |  |  |  |  | 0.306 | -0.190 |
| contract-weighted load, without the largest 1% | 5018 |  |  |  |  |  |  |  |  |  | 0.190 | -0.140 |
| contract-weighted load, without pairs priced more than 0.30 apart | 4566 |  |  |  |  |  |  |  |  |  | 0.258 | -0.160 |

**requesters**

| side | markets | days | contracts | premium | payout | gain | load | lo90 | hi90 | share | effective_days_contract_weighted | effective_days_market_weighted |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| requesters who bought rain cover (YES on a rain-pays market) | 2827 | 14.000 | 320,290.430 | 126,434.422 | 142,983.530 | 16,549.108 | -0.116 | -0.201 | -0.043 |  |  |  |
| requesters who bought NO | 2726 | 13.000 | 401,802.140 | 164,057.868 | 273,631.380 | 109,573.512 | -0.400 | -0.477 | -0.246 |  |  |  |
| all requesters, without wide sister pairs | 4566 | 14.000 | 545,520.500 | 235,849.391 | 331,839.230 | 95,989.839 | -0.289 | -0.344 | -0.184 |  |  |  |
| all requesters, wide sister pairs only | 502 | 9.000 | 193,764.070 | 60,194.819 | 96,745.680 | 36,550.861 | -0.378 | -0.385 | -0.364 |  |  |  |
| share of contracts first traded before 2026-11-30 | 5068 |  |  |  |  |  |  |  |  | 0.985 |  |  |
| share of contracts settled before 2026-11-30 | 5068 |  |  |  |  |  |  |  |  | 0.966 |  |  |
| effective settlement days (Kish) | 5068 | 14.000 |  |  |  |  |  |  |  |  | 5.251 | 9.402 |

markets: 5,068; settlement days: 14 (2026-11-19 to 2026-12-02); points: 2,781
first trade to window start, hours: median 20.1, 10th pct 7.1, 90th pct 55.7; markets first traded after the window opened: 3
taker side by contracts: {'no': 401802.14, 'yes': 337482.43}; block trades: 0
window hours of traded settled markets: max 24, over 25 h: 0
