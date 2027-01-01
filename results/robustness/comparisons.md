Paired comparisons of QLIKE (ratio < 1: the first model is better). Not pre-registered.

|                                                                       |   median ratio | lower loss   |   p (series) |   p (asset) |   90% CI low |   90% CI high |
|:----------------------------------------------------------------------|---------------:|:-------------|-------------:|------------:|-------------:|--------------:|
| ('development', 'squared returns', 'Analogue', 'HAR')                 |         1.101  | 1/15         |    0.002014  |   0.007812  |       1.054  |        1.162  |
| ('development', 'squared returns', 'Analogue+HAR', 'HAR')             |         1.012  | 6/15         |    0.3028    |   0.8203    |       0.9798 |        1.033  |
| ('development', 'squared returns', 'Kernel+HAR', 'HAR')               |         0.9944 | 10/15        |    0.7197    |   0.9102    |       0.9709 |        1.013  |
| ('development', 'squared returns', 'Kernel+HAR', 'Analogue+HAR')      |         0.9891 | 14/15        |    0.002625  |   0.007812  |       0.9779 |        0.9938 |
| ('development', 'squared returns', 'GJR', 'HAR')                      |         1.004  | 7/15         |    0.6788    |   0.8203    |       0.9592 |        1.048  |
| ('development', 'squared returns', 'GBM', 'HAR')                      |         1.522  | 0/15         |    6.104e-05 |   0.003906  |       1.327  |        1.638  |
| ('development', 'squared returns', 'GBM (log ratio)', 'HAR')          |         1.295  | 0/15         |    6.104e-05 |   0.003906  |       1.194  |        1.422  |
| ('development', 'squared returns', 'GBM (gamma, small)', 'HAR')       |         1.102  | 2/15         |    0.001526  |   0.003906  |       1.039  |        1.187  |
| ('development', 'squared returns', 'GBM (gamma, tuned)', 'HAR')       |         1.114  | 1/15         |    0.0001221 |   0.003906  |       1.081  |        1.225  |
| ('development', 'squared returns', 'GBM (gamma, tuned)', 'Analogue')  |         1.024  | 7/15         |    0.2293    |   0.25      |       0.9872 |        1.095  |
| ('confirmatory', 'squared returns', 'Analogue', 'HAR')                |         1.086  | 2/25         |    0.000103  |   0.01025   |       1.035  |        1.146  |
| ('confirmatory', 'squared returns', 'Analogue+HAR', 'HAR')            |         1.001  | 12/25        |    0.6721    |   0.804     |       0.9681 |        1.024  |
| ('confirmatory', 'squared returns', 'Kernel+HAR', 'HAR')              |         0.9884 | 19/25        |    0.07548   |   0.2769    |       0.9568 |        1.009  |
| ('confirmatory', 'squared returns', 'Kernel+HAR', 'Analogue+HAR')     |         0.9886 | 24/25        |    1.234e-05 |   6.104e-05 |       0.9821 |        0.9914 |
| ('confirmatory', 'squared returns', 'GJR', 'HAR')                     |         0.9853 | 14/25        |    0.731     |   0.5995    |       0.9743 |        1.051  |
| ('confirmatory', 'squared returns', 'GBM', 'HAR')                     |         1.423  | 0/25         |    5.96e-08  |   6.104e-05 |       1.377  |        1.614  |
| ('confirmatory', 'squared returns', 'GBM (log ratio)', 'HAR')         |         1.247  | 1/25         |    1.192e-07 |   6.104e-05 |       1.187  |        1.375  |
| ('confirmatory', 'squared returns', 'GBM (gamma, small)', 'HAR')      |         1.039  | 5/25         |    0.0008081 |   0.01025   |       1.022  |        1.131  |
| ('confirmatory', 'squared returns', 'GBM (gamma, tuned)', 'HAR')      |         1.091  | 3/25         |    0.000103  |   0.003357  |       1.049  |        1.19   |
| ('confirmatory', 'squared returns', 'GBM (gamma, tuned)', 'Analogue') |         0.9979 | 13/25        |    0.3388    |   0.4887    |       0.9798 |        1.074  |
| ('development', 'range-based', 'Analogue', 'HAR')                     |         1.194  | 1/10         |    0.003906  |   0.0625    |       1.087  |        1.312  |
| ('development', 'range-based', 'Analogue+HAR', 'HAR')                 |         1.039  | 2/10         |    0.08398   |   0.1875    |       0.99   |        1.08   |
| ('development', 'range-based', 'Kernel+HAR', 'HAR')                   |         1.04   | 3/10         |    0.1934    |   0.1875    |       0.9857 |        1.073  |
| ('development', 'range-based', 'Kernel+HAR', 'Analogue+HAR')          |         0.9911 | 7/10         |    0.2324    |   0.4375    |       0.9842 |        1.005  |
| ('development', 'range-based', 'GJR', 'HAR')                          |         1.085  | 1/10         |    0.04883   |   0.3125    |       0.8719 |        1.644  |
| ('development', 'range-based', 'GBM', 'HAR')                          |         1.872  | 0/10         |    0.001953  |   0.0625    |       1.513  |        1.914  |
| ('development', 'range-based', 'GBM (log ratio)', 'HAR')              |         1.284  | 0/10         |    0.001953  |   0.0625    |       1.259  |        1.638  |
| ('development', 'range-based', 'GBM (gamma, small)', 'HAR')           |         1.179  | 0/10         |    0.001953  |   0.0625    |       1.133  |        1.459  |
| ('development', 'range-based', 'GBM (gamma, tuned)', 'HAR')           |         1.457  | 0/10         |    0.001953  |   0.0625    |       1.251  |        1.591  |
| ('development', 'range-based', 'GBM (gamma, tuned)', 'Analogue')      |         1.236  | 1/10         |    0.003906  |   0.0625    |       1.072  |        1.303  |
| ('confirmatory', 'range-based', 'Analogue', 'HAR')                    |         1.214  | 0/16         |    3.052e-05 |   0.007812  |       1.211  |        1.34   |
| ('confirmatory', 'range-based', 'Analogue+HAR', 'HAR')                |         1.052  | 2/16         |    0.0004272 |   0.01562   |       1.04   |        1.093  |
| ('confirmatory', 'range-based', 'Kernel+HAR', 'HAR')                  |         1.035  | 3/16         |    0.004181  |   0.01562   |       1.026  |        1.083  |
| ('confirmatory', 'range-based', 'Kernel+HAR', 'Analogue+HAR')         |         0.9874 | 13/16        |    0.009186  |   0.1094    |       0.9794 |        0.9985 |
| ('confirmatory', 'range-based', 'GJR', 'HAR')                         |         1.071  | 5/16         |    0.04431   |   0.1484    |       0.9882 |        1.17   |
| ('confirmatory', 'range-based', 'GBM', 'HAR')                         |         1.72   | 0/16         |    3.052e-05 |   0.007812  |       1.514  |        1.948  |
| ('confirmatory', 'range-based', 'GBM (log ratio)', 'HAR')             |         1.279  | 0/16         |    3.052e-05 |   0.007812  |       1.274  |        1.462  |
| ('confirmatory', 'range-based', 'GBM (gamma, small)', 'HAR')          |         1.13   | 0/16         |    3.052e-05 |   0.007812  |       1.119  |        1.31   |
| ('confirmatory', 'range-based', 'GBM (gamma, tuned)', 'HAR')          |         1.263  | 0/16         |    3.052e-05 |   0.007812  |       1.212  |        1.463  |
| ('confirmatory', 'range-based', 'GBM (gamma, tuned)', 'Analogue')     |         1.037  | 6/16         |    0.2312    |   0.4609    |       0.9559 |        1.143  |
