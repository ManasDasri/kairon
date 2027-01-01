Diebold-Mariano on the cross-sectional mean loss of each day. Positive: the first model is better.

|                                                                          |         days |   mean gain (% of HAR loss) |   DM stat |         p |
|:-------------------------------------------------------------------------|-------------:|----------------------------:|----------:|----------:|
| ('development', 'hourly', 'Analogue', 'HAR')                             | 2233         |                     -7.093  |   -3.169  | 0.001529  |
| ('development', 'hourly', 'Analogue+HAR', 'HAR')                         | 2233         |                     -0.5371 |   -0.4841 | 0.6283    |
| ('development', 'hourly', 'Kernel+HAR', 'HAR')                           | 2233         |                      0.6741 |    0.9322 | 0.3513    |
| ('development', 'hourly', 'Kernel+HAR', 'Analogue+HAR')                  | 2233         |                      1.211  |    2.361  | 0.01822   |
| ('development', 'hourly', 'GJR', 'HAR')                                  | 2233         |                     -8.056  |   -3.939  | 8.188e-05 |
| ('development', 'hourly', 'GBM', 'HAR')                                  | 2233         |                    -28.26   |  -10.05   | 9.503e-24 |
| ('development', 'hourly', 'GBM (log ratio)', 'HAR')                      | 2233         |                    -14.89   |   -4.901  | 9.527e-07 |
| ('development', 'hourly', 'GBM (gamma, small)', 'HAR')                   | 2233         |                     -2.464  |   -1.091  | 0.2752    |
| ('development', 'hourly', 'GBM (gamma, tuned)', 'HAR')                   | 2233         |                     -3.88   |   -2.48   | 0.01314   |
| ('development', 'hourly', 'GBM (gamma, tuned)', 'Analogue')              | 2233         |                      3.212  |    2.228  | 0.02591   |
| ('development', 'daily', 'Analogue', 'HAR')                              |    1.798e+04 |                     -9.361  |   -2.462  | 0.01381   |
| ('development', 'daily', 'Analogue+HAR', 'HAR')                          |    1.798e+04 |                      0.7038 |    0.4146 | 0.6784    |
| ('development', 'daily', 'Kernel+HAR', 'HAR')                            |    1.798e+04 |                      1.465  |    0.93   | 0.3524    |
| ('development', 'daily', 'Kernel+HAR', 'Analogue+HAR')                   |    1.798e+04 |                      0.7612 |    2.544  | 0.01096   |
| ('development', 'daily', 'GJR', 'HAR')                                   |    1.798e+04 |                      2.256  |    1.872  | 0.06123   |
| ('development', 'daily', 'GBM', 'HAR')                                   |    1.798e+04 |                    -42.37   |   -5.978  | 2.259e-09 |
| ('development', 'daily', 'GBM (log ratio)', 'HAR')                       |    1.798e+04 |                    -21.04   |   -4.467  | 7.927e-06 |
| ('development', 'daily', 'GBM (gamma, small)', 'HAR')                    |    1.798e+04 |                     -6.889  |   -2.266  | 0.02347   |
| ('development', 'daily', 'GBM (gamma, tuned)', 'HAR')                    |    1.798e+04 |                     -9.784  |   -2.845  | 0.004439  |
| ('development', 'daily', 'GBM (gamma, tuned)', 'Analogue')               |    1.798e+04 |                     -0.4236 |   -0.2573 | 0.7969    |
| ('development', 'daily, range-based', 'Analogue', 'HAR')                 |    1.745e+04 |                    -20.79   |   -5.496  | 3.886e-08 |
| ('development', 'daily, range-based', 'Analogue+HAR', 'HAR')             |    1.745e+04 |                     -2.921  |   -1.844  | 0.0652    |
| ('development', 'daily, range-based', 'Kernel+HAR', 'HAR')               |    1.745e+04 |                     -2.393  |   -1.552  | 0.1207    |
| ('development', 'daily, range-based', 'Kernel+HAR', 'Analogue+HAR')      |    1.745e+04 |                      0.5274 |    1.445  | 0.1486    |
| ('development', 'daily, range-based', 'GJR', 'HAR')                      |    1.745e+04 |                   -101.6    |  -16.67   | 2.337e-62 |
| ('development', 'daily, range-based', 'GBM', 'HAR')                      |    1.745e+04 |                    -63.99   |   -7.954  | 1.805e-15 |
| ('development', 'daily, range-based', 'GBM (log ratio)', 'HAR')          |    1.745e+04 |                    -78.3    |   -8.255  | 1.515e-16 |
| ('development', 'daily, range-based', 'GBM (gamma, small)', 'HAR')       |    1.745e+04 |                    -55.34   |   -7.355  | 1.907e-13 |
| ('development', 'daily, range-based', 'GBM (gamma, tuned)', 'HAR')       |    1.745e+04 |                    -73.16   |   -7.633  | 2.293e-14 |
| ('development', 'daily, range-based', 'GBM (gamma, tuned)', 'Analogue')  |    1.745e+04 |                    -52.36   |   -6.153  | 7.614e-10 |
| ('confirmatory', 'hourly', 'Analogue', 'HAR')                            | 2233         |                     -3.674  |   -2.147  | 0.03183   |
| ('confirmatory', 'hourly', 'Analogue+HAR', 'HAR')                        | 2233         |                      1.472  |    1.797  | 0.07238   |
| ('confirmatory', 'hourly', 'Kernel+HAR', 'HAR')                          | 2233         |                      2.187  |    2.755  | 0.005878  |
| ('confirmatory', 'hourly', 'Kernel+HAR', 'Analogue+HAR')                 | 2233         |                      0.7147 |    3.932  | 8.426e-05 |
| ('confirmatory', 'hourly', 'GJR', 'HAR')                                 | 2233         |                     -9.329  |   -3.672  | 0.0002402 |
| ('confirmatory', 'hourly', 'GBM', 'HAR')                                 | 2233         |                    -31.43   |   -8.164  | 3.237e-16 |
| ('confirmatory', 'hourly', 'GBM (log ratio)', 'HAR')                     | 2233         |                    -14.4    |   -5.207  | 1.923e-07 |
| ('confirmatory', 'hourly', 'GBM (gamma, small)', 'HAR')                  | 2233         |                     -1.571  |   -0.9941 | 0.3202    |
| ('confirmatory', 'hourly', 'GBM (gamma, tuned)', 'HAR')                  | 2233         |                     -3.126  |   -1.801  | 0.07176   |
| ('confirmatory', 'hourly', 'GBM (gamma, tuned)', 'Analogue')             | 2233         |                      0.5483 |    0.5361 | 0.5919    |
| ('confirmatory', 'daily', 'Analogue', 'HAR')                             |    1.172e+04 |                    -12.09   |   -3.605  | 0.0003121 |
| ('confirmatory', 'daily', 'Analogue+HAR', 'HAR')                         |    1.172e+04 |                      0.3729 |    0.2249 | 0.8221    |
| ('confirmatory', 'daily', 'Kernel+HAR', 'HAR')                           |    1.172e+04 |                      2.523  |    1.622  | 0.1048    |
| ('confirmatory', 'daily', 'Kernel+HAR', 'Analogue+HAR')                  |    1.172e+04 |                      2.15   |    5.071  | 3.967e-07 |
| ('confirmatory', 'daily', 'GJR', 'HAR')                                  |    1.172e+04 |                     -2.889  |   -0.8435 | 0.399     |
| ('confirmatory', 'daily', 'GBM', 'HAR')                                  |    1.172e+04 |                    -73.05   |   -7.655  | 1.938e-14 |
| ('confirmatory', 'daily', 'GBM (log ratio)', 'HAR')                      |    1.172e+04 |                    -29.76   |   -6.832  | 8.366e-12 |
| ('confirmatory', 'daily', 'GBM (gamma, small)', 'HAR')                   |    1.172e+04 |                     -7.633  |   -2.708  | 0.006764  |
| ('confirmatory', 'daily', 'GBM (gamma, tuned)', 'HAR')                   |    1.172e+04 |                    -11.84   |   -4.008  | 6.12e-05  |
| ('confirmatory', 'daily', 'GBM (gamma, tuned)', 'Analogue')              |    1.172e+04 |                      0.2545 |    0.1293 | 0.8971    |
| ('confirmatory', 'daily, range-based', 'Analogue', 'HAR')                |    1.107e+04 |                    -32.01   |   -7.016  | 2.28e-12  |
| ('confirmatory', 'daily, range-based', 'Analogue+HAR', 'HAR')            |    1.107e+04 |                     -7.559  |   -3.739  | 0.0001849 |
| ('confirmatory', 'daily, range-based', 'Kernel+HAR', 'HAR')              |    1.107e+04 |                     -4.785  |   -2.376  | 0.01752   |
| ('confirmatory', 'daily, range-based', 'Kernel+HAR', 'Analogue+HAR')     |    1.107e+04 |                      2.774  |    3.678  | 0.0002349 |
| ('confirmatory', 'daily, range-based', 'GJR', 'HAR')                     |    1.107e+04 |                    -12.02   |   -2.116  | 0.03432   |
| ('confirmatory', 'daily, range-based', 'GBM', 'HAR')                     |    1.107e+04 |                    -93.25   |   -6.39   | 1.657e-10 |
| ('confirmatory', 'daily, range-based', 'GBM (log ratio)', 'HAR')         |    1.107e+04 |                    -34.98   |   -6.323  | 2.568e-10 |
| ('confirmatory', 'daily, range-based', 'GBM (gamma, small)', 'HAR')      |    1.107e+04 |                    -17.36   |   -4.562  | 5.07e-06  |
| ('confirmatory', 'daily, range-based', 'GBM (gamma, tuned)', 'HAR')      |    1.107e+04 |                    -26.97   |   -5.31   | 1.097e-07 |
| ('confirmatory', 'daily, range-based', 'GBM (gamma, tuned)', 'Analogue') |    1.107e+04 |                      5.049  |    1.586  | 0.1127    |
