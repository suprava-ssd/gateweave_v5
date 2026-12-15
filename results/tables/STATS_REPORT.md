# Statistics report

## RQ2 E2: per-seed mean CCT, GateWeave(gate) vs baselines (+P99 ratio, cluster bootstrap)
```text
family  stratum    test          base  n_seeds  median_diff_cct_us  rank_biserial      p  p_min_possible  p99_ratio  p99_lo  p99_hi  median_diff_gate_mass  frac_seeds_dominate         role  p_holm
RQ2_E2 zipf=0.0 gw-gate      lossless       20             -1.1445        -0.8095 0.0007             0.0     1.0067  0.9755  1.0183                -0.0001                 0.00 confirmatory  0.0028
RQ2_E2 zipf=0.0 gw-gate      taildrop       20             -1.1445        -0.8095 0.0007             0.0     1.0067  0.9759  1.0183                -0.0001                 0.00  exploratory  0.0035
RQ2_E2 zipf=0.0 gw-gate          trim       20             -1.1445        -0.8095 0.0007             0.0     1.0067  0.9760  1.0183                -0.0001                 0.00 confirmatory  0.0028
RQ2_E2 zipf=0.0 gw-gate      capacity       20             -1.1445        -0.8095 0.0007             0.0     1.0067  0.9755  1.0183                -0.0001                 0.00  exploratory  0.0035
RQ2_E2 zipf=0.0 gw-gate capacity-rand       20             -1.2138        -0.8857 0.0001             0.0     1.0080  0.9857  1.0192                -0.0001                 0.00  exploratory  0.0008
RQ2_E2 zipf=0.0 gw-gate  capacity-bpr       20             -1.1445        -0.8095 0.0007             0.0     1.0067  0.9759  1.0183                -0.0001                 0.00 confirmatory  0.0028
RQ2_E2 zipf=0.0 gw-gate           mlt       20             -1.1445        -0.8095 0.0007             0.0     1.0067  0.9755  1.0183                -0.0001                 0.00 confirmatory  0.0028
RQ2_E2 zipf=0.0 gw-gate    optireduce       20             -1.1445        -0.8095 0.0007             0.0     1.0067  0.9760  1.0183                -0.0001                 0.00  exploratory  0.0035
RQ2_E2 zipf=0.0 gw-gate       celeris       20             -1.1445        -0.8095 0.0007             0.0     1.0067  0.9759  1.0183                -0.0001                 0.00  exploratory  0.0035
RQ2_E2 zipf=0.0 gw-gate       gw-slot       20             -0.6176        -1.0000 0.0000             0.0     0.9951  0.9899  0.9951                 0.0001                 1.00  exploratory  0.0001
RQ2_E2 zipf=0.0 gw-gate     gw-random       20             -0.2001        -0.8000 0.0009             0.0     0.9952  0.9674  1.0275                 0.0008                 0.90  exploratory  0.0035
RQ2_E2 zipf=0.5 gw-gate      lossless       20           -188.3175        -1.0000 0.0000             0.0     0.3699  0.3634  0.4168                -0.0342                 0.00 confirmatory  0.0000
RQ2_E2 zipf=0.5 gw-gate      taildrop       20           -699.9869        -1.0000 0.0000             0.0     0.1605  0.1152  0.1607                -0.0342                 0.00  exploratory  0.0001
RQ2_E2 zipf=0.5 gw-gate          trim       20           -188.3052        -1.0000 0.0000             0.0     0.3699  0.3634  0.4168                -0.0342                 0.00 confirmatory  0.0000
RQ2_E2 zipf=0.5 gw-gate      capacity       20            -16.1916        -1.0000 0.0000             0.0     0.9222  0.9178  0.9266                 0.1008                 1.00  exploratory  0.0001
RQ2_E2 zipf=0.5 gw-gate capacity-rand       20            -16.1670        -1.0000 0.0000             0.0     0.9230  0.9217  0.9273                 0.1006                 1.00  exploratory  0.0001
RQ2_E2 zipf=0.5 gw-gate  capacity-bpr       20            -16.1137        -1.0000 0.0000             0.0     0.9230  0.9205  0.9273                 0.0056                 1.00 confirmatory  0.0000
RQ2_E2 zipf=0.5 gw-gate           mlt       20            -36.0357        -1.0000 0.0000             0.0     0.6997  0.6444  0.7148                 0.0025                 1.00 confirmatory  0.0000
RQ2_E2 zipf=0.5 gw-gate    optireduce       20           -380.4049        -1.0000 0.0000             0.0     0.2454  0.2412  0.2763                 0.0654                 1.00  exploratory  0.0001
RQ2_E2 zipf=0.5 gw-gate       celeris       20           -939.5274        -1.0000 0.0000             0.0     0.1235  0.1214  0.1392                 0.0654                 1.00  exploratory  0.0001
RQ2_E2 zipf=0.5 gw-gate       gw-slot       20             -2.3146        -1.0000 0.0000             0.0     0.9843  0.9828  0.9889                 0.0141                 1.00  exploratory  0.0001
RQ2_E2 zipf=0.5 gw-gate     gw-random       20              0.7393         1.0000 0.0000             0.0     1.0056  1.0046  1.0093                 0.0535                 0.00  exploratory  0.0001
RQ2_E2 zipf=1.0 gw-gate      lossless       20           -454.2774        -1.0000 0.0000             0.0     0.2373  0.2373  0.2553                -0.1350                 0.00 confirmatory  0.0000
RQ2_E2 zipf=1.0 gw-gate      taildrop       20          -1564.7453        -1.0000 0.0000             0.0     0.0890  0.0817  0.0952                -0.1350                 0.00  exploratory  0.0001
RQ2_E2 zipf=1.0 gw-gate          trim       20           -454.2774        -1.0000 0.0000             0.0     0.2373  0.2373  0.2553                -0.1350                 0.00 confirmatory  0.0000
RQ2_E2 zipf=1.0 gw-gate      capacity       20             -7.4518        -0.9905 0.0000             0.0     1.1608  0.9815  1.1951                 0.2492                 0.95  exploratory  0.0001
RQ2_E2 zipf=1.0 gw-gate capacity-rand       20             -6.6947        -0.9905 0.0000             0.0     1.1642  1.0030  1.1966                 0.2493                 0.95  exploratory  0.0001
RQ2_E2 zipf=1.0 gw-gate  capacity-bpr       20             -6.6660        -0.9905 0.0000             0.0     1.1642  1.0045  1.1966                 0.0378                 0.95 confirmatory  0.0000
RQ2_E2 zipf=1.0 gw-gate           mlt       20           -298.8237        -1.0000 0.0000             0.0     0.3254  0.3071  0.3362                -0.0879                 0.00 confirmatory  0.0000
RQ2_E2 zipf=1.0 gw-gate    optireduce       20           -783.6566        -1.0000 0.0000             0.0     0.1579  0.1578  0.1709                 0.1785                 1.00  exploratory  0.0001
RQ2_E2 zipf=1.0 gw-gate       celeris       20          -1753.1881        -1.0000 0.0000             0.0     0.0792  0.0792  0.0852                 0.1785                 1.00  exploratory  0.0001
RQ2_E2 zipf=1.0 gw-gate       gw-slot       20            -92.5062        -1.0000 0.0000             0.0     0.5873  0.5843  0.6271                -0.0064                 0.00  exploratory  0.0001
RQ2_E2 zipf=1.0 gw-gate     gw-random       20              0.4798         1.0000 0.0000             0.0     1.0000  0.9996  1.0046                 0.0735                 0.00  exploratory  0.0001
RQ2_E2 zipf=1.5 gw-gate      lossless       20           -430.6076        -1.0000 0.0000             0.0     0.3208  0.2994  0.3265                -0.1947                 0.00 confirmatory  0.0000
RQ2_E2 zipf=1.5 gw-gate      taildrop       20          -1691.0843        -1.0000 0.0000             0.0     0.1244  0.1047  0.1267                -0.1947                 0.00  exploratory  0.0001
RQ2_E2 zipf=1.5 gw-gate          trim       20           -430.6076        -1.0000 0.0000             0.0     0.3208  0.2994  0.3265                -0.1947                 0.00 confirmatory  0.0000
RQ2_E2 zipf=1.5 gw-gate      capacity       20            103.9710         1.0000 0.0000             0.0     1.9092  1.5405  1.9602                 0.4067                 0.00  exploratory  0.0001
RQ2_E2 zipf=1.5 gw-gate capacity-rand       20            105.7323         1.0000 0.0000             0.0     1.9353  1.6037  1.9711                 0.4069                 0.00  exploratory  0.0001
RQ2_E2 zipf=1.5 gw-gate  capacity-bpr       20            105.7487         1.0000 0.0000             0.0     1.9353  1.6039  1.9711                 0.1402                 0.00 confirmatory  0.0000
RQ2_E2 zipf=1.5 gw-gate           mlt       20           -328.7530        -1.0000 0.0000             0.0     0.3895  0.3705  0.4007                -0.1488                 0.00 confirmatory  0.0000
RQ2_E2 zipf=1.5 gw-gate    optireduce       20           -803.0040        -1.0000 0.0000             0.0     0.2135  0.1992  0.2173                 0.2990                 1.00  exploratory  0.0001
RQ2_E2 zipf=1.5 gw-gate       celeris       20          -1904.8075        -1.0000 0.0000             0.0     0.1070  0.0999  0.1090                 0.2990                 1.00  exploratory  0.0001
RQ2_E2 zipf=1.5 gw-gate       gw-slot       20           -165.2918        -1.0000 0.0000             0.0     0.5940  0.5940  0.6348                -0.0435                 0.00  exploratory  0.0001
RQ2_E2 zipf=1.5 gw-gate     gw-random       20              0.8951         1.0000 0.0000             0.0     1.0014  0.9990  1.0020                 0.0774                 0.00  exploratory  0.0001
```

## E2: per-seed summary (95% bootstrap CI over seeds)
```text
         cond  zipf  n_seeds  cct_mean_us        lo        hi  gate_mass  mass_lo  mass_hi
     capacity   0.0       20     177.2592  177.1129  177.4054     1.0000   1.0000   1.0000
     capacity   0.5       20     204.6843  203.8958  205.3853     0.8648   0.8646   0.8650
     capacity   1.0       20     203.3523  202.1611  204.5156     0.6158   0.6154   0.6161
     capacity   1.5       20     201.1044  199.4375  202.6770     0.3982   0.3979   0.3985
 capacity-bpr   0.0       20     177.2592  177.1096  177.4029     1.0000   1.0000   1.0000
 capacity-bpr   0.5       20     204.6299  203.8614  205.3532     0.9602   0.9601   0.9603
 capacity-bpr   1.0       20     203.1016  201.9624  204.2752     0.8275   0.8274   0.8277
 capacity-bpr   1.5       20     200.0428  198.1713  201.8004     0.6650   0.6647   0.6652
capacity-rand   0.0       20     177.3272  177.1895  177.4579     1.0000   1.0000   1.0000
capacity-rand   0.5       20     204.6634  203.8798  205.3889     0.8647   0.8644   0.8650
capacity-rand   1.0       20     203.1315  201.8953  204.2913     0.6157   0.6153   0.6160
capacity-rand   1.5       20     200.0595  198.2761  201.8069     0.3981   0.3978   0.3984
      celeris   0.0       20     177.2592  177.1068  177.4054     1.0000   1.0000   1.0000
      celeris   0.5       20    1129.8140 1117.0663 1141.9009     0.9001   0.8981   0.9020
      celeris   1.0       20    1955.7815 1929.5788 1981.4236     0.6864   0.6833   0.6899
      celeris   1.5       20    2229.9955 2183.3742 2277.6296     0.5059   0.5022   0.5096
      gw-gate   0.0       20     176.2425  176.0170  176.6084     0.9997   0.9993   0.9999
      gw-gate   0.5       20     188.9447  188.8137  189.1046     0.9655   0.9647   0.9663
      gw-gate   1.0       20     196.5149  195.7970  197.3694     0.8651   0.8632   0.8671
      gw-gate   1.5       20     305.9019  304.1843  307.6081     0.8054   0.8031   0.8076
    gw-random   0.0       20     176.4476  176.1958  176.8035     0.9988   0.9979   0.9992
    gw-random   0.5       20     188.2127  188.0997  188.3256     0.9121   0.9110   0.9133
    gw-random   1.0       20     196.0089  195.2916  196.8194     0.7916   0.7898   0.7933
    gw-random   1.5       20     304.9701  303.3198  306.7975     0.7279   0.7262   0.7298
      gw-slot   0.0       20     176.8868  176.6294  177.2879     0.9996   0.9991   0.9999
      gw-slot   0.5       20     191.2703  191.1238  191.4243     0.9514   0.9507   0.9523
      gw-slot   1.0       20     288.9209  286.4537  291.3373     0.8721   0.8707   0.8734
      gw-slot   1.5       20     472.5247  469.1014  476.5407     0.8494   0.8480   0.8509
     lossless   0.0       20     177.2592  177.1170  177.4038     1.0000   1.0000   1.0000
     lossless   0.5       20     377.5536  373.6392  381.7159     1.0000   1.0000   1.0000
     lossless   1.0       20     652.8433  644.2844  662.0734     1.0000   1.0000   1.0000
     lossless   1.5       20     744.2492  728.0573  761.0100     1.0000   1.0000   1.0000
          mlt   0.0       20     177.2592  177.1076  177.4062     1.0000   1.0000   1.0000
          mlt   0.5       20     226.5529  224.0046  229.1624     0.9629   0.9627   0.9631
          mlt   1.0       20     497.1994  490.0017  504.5922     0.9533   0.9532   0.9535
          mlt   1.5       20     636.7771  624.7648  648.9363     0.9535   0.9532   0.9537
   optireduce   0.0       20     177.2592  177.1052  177.4066     1.0000   1.0000   1.0000
   optireduce   0.5       20     569.9070  564.2426  575.9150     0.9001   0.8982   0.9020
   optireduce   1.0       20     982.8907  970.1135  996.0095     0.6864   0.6830   0.6898
   optireduce   1.5       20    1119.9978 1096.9182 1145.5076     0.5059   0.5022   0.5097
     taildrop   0.0       20     177.2592  177.1104  177.4017     1.0000   1.0000   1.0000
     taildrop   0.5       20     886.7178  862.7438  913.0326     1.0000   1.0000   1.0000
     taildrop   1.0       20    1764.4146 1737.3271 1791.7639     1.0000   1.0000   1.0000
     taildrop   1.5       20    1973.1504 1923.9258 2021.4776     1.0000   1.0000   1.0000
         trim   0.0       20     177.2592  177.1068  177.4095     1.0000   1.0000   1.0000
         trim   0.5       20     377.5523  373.6207  381.5144     1.0000   1.0000   1.0000
         trim   1.0       20     652.8433  643.9297  661.8514     1.0000   1.0000   1.0000
         trim   1.5       20     744.2492  727.7253  760.6311     1.0000   1.0000   1.0000
```

## RQ2 E2_trace: per-seed mean CCT, GateWeave(gate) vs baselines (+P99 ratio, cluster bootstrap)
```text
      family stratum    test          base  n_seeds  median_diff_cct_us  rank_biserial   p  p_min_possible  p99_ratio  p99_lo  p99_hi  median_diff_gate_mass  frac_seeds_dominate         role  p_holm
RQ2_E2_trace zipf=-1 gw-gate      lossless       20            -89.4709           -1.0 0.0             0.0     0.5729  0.5714  0.5764                -0.0461                  0.0 confirmatory     0.0
RQ2_E2_trace zipf=-1 gw-gate      taildrop       20           -501.6857           -1.0 0.0             0.0     0.2770  0.2765  0.2773                -0.0461                  0.0  exploratory     0.0
RQ2_E2_trace zipf=-1 gw-gate          trim       20            -89.4709           -1.0 0.0             0.0     0.5729  0.5714  0.5765                -0.0461                  0.0 confirmatory     0.0
RQ2_E2_trace zipf=-1 gw-gate      capacity       20            -19.5808           -1.0 0.0             0.0     0.9230  0.9211  0.9239                 0.0149                  1.0  exploratory     0.0
RQ2_E2_trace zipf=-1 gw-gate capacity-rand       20            -19.5357           -1.0 0.0             0.0     0.9227  0.9209  0.9240                 0.0148                  1.0  exploratory     0.0
RQ2_E2_trace zipf=-1 gw-gate  capacity-bpr       20            -19.5860           -1.0 0.0             0.0     0.9234  0.9217  0.9243                -0.0074                  0.0 confirmatory     0.0
RQ2_E2_trace zipf=-1 gw-gate           mlt       20            -25.5324           -1.0 0.0             0.0     0.8939  0.8918  0.8957                -0.0106                  0.0 confirmatory     0.0
RQ2_E2_trace zipf=-1 gw-gate    optireduce       20           -231.2866           -1.0 0.0             0.0     0.3792  0.3782  0.3814                -0.0070                  0.0  exploratory     0.0
RQ2_E2_trace zipf=-1 gw-gate       celeris       20           -639.7950           -1.0 0.0             0.0     0.1915  0.1910  0.1925                -0.0070                  0.0  exploratory     0.0
RQ2_E2_trace zipf=-1 gw-gate       gw-slot       20             -2.1455           -1.0 0.0             0.0     0.9935  0.9909  0.9942                 0.0011                  1.0  exploratory     0.0
RQ2_E2_trace zipf=-1 gw-gate     gw-random       20              2.5078            1.0 0.0             0.0     1.0209  1.0192  1.0225                 0.0245                  0.0  exploratory     0.0
```

## E2_trace: per-seed summary (95% bootstrap CI over seeds)
```text
         cond  zipf  n_seeds  cct_mean_us       lo       hi  gate_mass  mass_lo  mass_hi
     capacity    -1       20     206.8745 206.6799 207.0432     0.9390   0.9387   0.9392
 capacity-bpr    -1       20     206.8454 206.6619 207.0224     0.9613   0.9612   0.9615
capacity-rand    -1       20     206.8487 206.6565 207.0060     0.9390   0.9388   0.9393
      celeris    -1       20     827.7025 825.6650 829.7240     0.9609   0.9607   0.9611
      gw-gate    -1       20     187.2911 187.2160 187.3758     0.9536   0.9529   0.9541
    gw-random    -1       20     184.8224 184.7186 184.9237     0.9292   0.9287   0.9296
      gw-slot    -1       20     189.4230 189.3444 189.5065     0.9525   0.9517   0.9530
     lossless    -1       20     276.9513 276.2955 277.5798     1.0000   1.0000   1.0000
          mlt    -1       20     212.7353 212.4965 212.9295     0.9645   0.9644   0.9647
   optireduce    -1       20     418.8513 417.8699 419.8270     0.9609   0.9607   0.9611
     taildrop    -1       20     688.9120 688.2996 689.4625     1.0000   1.0000   1.0000
         trim    -1       20     276.9657 276.2963 277.6528     1.0000   1.0000   1.0000
```

## RQ2 E3 gray failure: GateWeave vs baselines
```text
family     stratum    test         base  n_seeds  median_diff_cct_us  rank_biserial      p  p_min_possible  p99_ratio  p99_lo  p99_hi  median_diff_gate_mass  frac_seeds_dominate         role  p_holm
RQ2_E3 gray_p=0.01 gw-gate     lossless       20           -145.9319        -1.0000 0.0000             0.0     0.7146  0.7062  0.8086                -0.0631                  0.0 confirmatory  0.0000
RQ2_E3 gray_p=0.01 gw-gate     taildrop       20           -724.4561        -1.0000 0.0000             0.0     0.5276  0.5249  0.5284                -0.0631                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.01 gw-gate         trim       20           -260.2123        -1.0000 0.0000             0.0     0.5359  0.5155  0.6630                -0.0631                  0.0 confirmatory  0.0000
RQ2_E3 gray_p=0.01 gw-gate          mlt       20            -48.6139        -0.9905 0.0000             0.0     0.8646  0.7005  0.9467                -0.0049                  0.0 confirmatory  0.0000
RQ2_E3 gray_p=0.01 gw-gate   optireduce       20           -560.9215        -1.0000 0.0000             0.0     0.5890  0.5865  0.5915                 0.0203                  1.0  exploratory  0.0001
RQ2_E3 gray_p=0.01 gw-gate      celeris       20          -2209.0671        -1.0000 0.0000             0.0     0.2952  0.2938  0.2965                 0.0203                  1.0  exploratory  0.0001
RQ2_E3 gray_p=0.01 gw-gate         reps       20            -95.5936        -1.0000 0.0000             0.0     0.8832  0.8061  0.8867                -0.0631                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.01 gw-gate   spraysense       20           -260.2123        -1.0000 0.0000             0.0     0.5359  0.5158  0.6626                -0.0631                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.01 gw-gate linkguardian       20             -6.8665        -0.5238 0.0400             0.0     0.8850  0.8803  0.8885                -0.0631                  0.0  exploratory  0.1999
RQ2_E3 gray_p=0.01 gw-gate       varuna       20             -6.9045        -0.5238 0.0400             0.0     0.8851  0.8804  0.8888                -0.0631                  0.0  exploratory  0.1999
RQ2_E3 gray_p=0.01 gw-gate        shift       20            -86.4206        -1.0000 0.0000             0.0     0.8850  0.8805  0.8888                -0.0631                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.01 gw-gate gw-gate-nofo       20              0.0000        -1.0000 0.3173             0.0     1.0000  1.0000  1.0000                 0.0000                  0.0  exploratory  0.9519
RQ2_E3 gray_p=0.02 gw-gate     lossless       20           -206.4958        -1.0000 0.0000             0.0     0.8835  0.6971  1.0044                -0.0634                  0.0 confirmatory  0.0000
RQ2_E3 gray_p=0.02 gw-gate     taildrop       20           -705.0494        -1.0000 0.0000             0.0     0.6588  0.4855  0.7444                -0.0634                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.02 gw-gate         trim       20           -371.7129        -1.0000 0.0000             0.0     0.6830  0.5547  0.8590                -0.0634                  0.0 confirmatory  0.0000
RQ2_E3 gray_p=0.02 gw-gate          mlt       20            -62.1179        -1.0000 0.0000             0.0     0.8983  0.7207  1.0111                -0.0050                  0.0 confirmatory  0.0000
RQ2_E3 gray_p=0.02 gw-gate   optireduce       20           -536.8165        -1.0000 0.0000             0.0     0.7399  0.5886  0.8339                 0.0200                  1.0  exploratory  0.0001
RQ2_E3 gray_p=0.02 gw-gate      celeris       20          -2184.6885        -1.0000 0.0000             0.0     0.3709  0.2951  0.4180                 0.0200                  1.0  exploratory  0.0001
RQ2_E3 gray_p=0.02 gw-gate         reps       20            -19.0320        -0.6762 0.0064             0.0     1.1118  0.8856  1.2531                -0.0634                  0.0  exploratory  0.0447
RQ2_E3 gray_p=0.02 gw-gate   spraysense       20           -312.3741        -1.0000 0.0000             0.0     0.6830  0.5547  0.8525                -0.0634                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.02 gw-gate linkguardian       20             18.0850         0.0476 0.8695             0.0     1.1118  0.8845  1.2531                -0.0634                  0.0  exploratory  1.0000
RQ2_E3 gray_p=0.02 gw-gate       varuna       20             18.0745         0.0476 0.8695             0.0     1.1117  0.8853  1.2531                -0.0634                  0.0  exploratory  1.0000
RQ2_E3 gray_p=0.02 gw-gate        shift       20            -30.6641        -0.7333 0.0027             0.0     1.1118  0.8853  1.2532                -0.0634                  0.0  exploratory  0.0217
RQ2_E3 gray_p=0.02 gw-gate gw-gate-nofo       20              0.0000        -1.0000 0.0277             0.0     0.9699  0.8023  1.0000                 0.0000                  0.0  exploratory  0.1662
RQ2_E3 gray_p=0.05 gw-gate     lossless       20           -751.2681        -1.0000 0.0000             0.0     0.8007  0.7138  0.8411                -0.0724                  0.0 confirmatory  0.0000
RQ2_E3 gray_p=0.05 gw-gate     taildrop       20          -1098.3049        -1.0000 0.0000             0.0     0.6357  0.5926  0.7363                -0.0724                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.05 gw-gate         trim       20           -874.7555        -1.0000 0.0000             0.0     0.7043  0.5425  0.7396                -0.0724                  0.0 confirmatory  0.0000
RQ2_E3 gray_p=0.05 gw-gate          mlt       20           -519.7440        -1.0000 0.0000             0.0     0.9215  0.8143  0.9761                -0.0139                  0.0 confirmatory  0.0000
RQ2_E3 gray_p=0.05 gw-gate   optireduce       20           -874.8316        -1.0000 0.0000             0.0     0.7994  0.7296  0.8246                 0.0116                  1.0  exploratory  0.0001
RQ2_E3 gray_p=0.05 gw-gate      celeris       20          -2520.9521        -1.0000 0.0000             0.0     0.4007  0.3702  0.4133                 0.0116                  1.0  exploratory  0.0001
RQ2_E3 gray_p=0.05 gw-gate         reps       20           -344.5099        -1.0000 0.0000             0.0     1.2013  1.0964  1.2392                -0.0724                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.05 gw-gate   spraysense       20           -481.4592        -1.0000 0.0000             0.0     0.7074  0.6620  0.7570                -0.0724                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.05 gw-gate linkguardian       20           -320.8353        -1.0000 0.0000             0.0     1.2013  1.0971  1.2392                -0.0724                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.05 gw-gate       varuna       20           -320.1483        -1.0000 0.0000             0.0     1.2013  1.0998  1.2392                -0.0724                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.05 gw-gate        shift       20           -350.1888        -1.0000 0.0000             0.0     1.2014  1.1084  1.2392                -0.0724                  0.0  exploratory  0.0001
RQ2_E3 gray_p=0.05 gw-gate gw-gate-nofo       20           -470.4539        -1.0000 0.0000             0.0     0.9465  0.7780  0.9895                -0.0088                  0.0  exploratory  0.0001
```

## RQ2 E3 detection and loss before/after failover
```text
 gray_p  seeds  detected_frac  median_detect_layer  n_paired  median_lost_before  median_lost_after  p_wilcoxon  p_min_possible
   0.01     20            0.1                  2.0         2             76.0000            76.8333      1.0000          0.5000
   0.02     20            0.3                  2.0         6            172.1667            67.3250      0.0312          0.0312
   0.05     20            1.0                  1.0        20            430.5000            94.5000      0.0000          0.0000
```

## RQ2 E7 ablations (gw-gate vs variants)
```text
family     stratum    test           base  n_seeds  median_diff_cct_us  rank_biserial      p  p_min_possible  p99_ratio  p99_lo  p99_hi  median_diff_gate_mass  frac_seeds_dominate        role  p_holm
RQ2_E7 gray_p=0.05 gw-gate   gw-gate-nofo       20           -470.4539        -1.0000 0.0000             0.0     0.9465  0.7817  0.9922                -0.0088                 0.00 exploratory  0.0000
RQ2_E7 gray_p=0.05 gw-gate      gw-random       20              3.3874         0.1238 0.6477             0.0     1.0112  0.9326  1.2054                 0.0329                 0.35 exploratory  0.6477
RQ2_E7 gray_p=0.05 gw-gate gw-random-nofo       20           -467.6244        -1.0000 0.0000             0.0     0.9324  0.7413  0.9891                 0.0217                 1.00 exploratory  0.0000
```

## RQ2 E9 sensitivity: ranking stability across RTO / NACK / buffer settings
```text
                                              variant  kendall_tau_vs_reference  gw_gate_faster_than_lossless
 rto=1e-03|nack=2e-05|buf=256|gap=3e-05|bl=0.1|tb=1.5                    1.0000                          True
 rto=2e-04|nack=2e-05|buf=256|gap=3e-05|bl=0.1|tb=1.5                    0.9000                          True
 rto=5e-04|nack=1e-05|buf=256|gap=3e-05|bl=0.1|tb=1.5                    1.0000                          True
 rto=5e-04|nack=2e-05|buf=128|gap=3e-05|bl=0.1|tb=1.5                    0.9759                          True
 rto=5e-04|nack=2e-05|buf=256|gap=1e-04|bl=0.1|tb=1.5                    1.0000                          True
 rto=5e-04|nack=2e-05|buf=256|gap=1e-05|bl=0.1|tb=1.5                    1.0000                          True
rto=5e-04|nack=2e-05|buf=256|gap=3e-05|bl=0.05|tb=1.5                    1.0000                          True
rto=5e-04|nack=2e-05|buf=256|gap=3e-05|bl=0.1|tb=1.25                    1.0000                          True
 rto=5e-04|nack=2e-05|buf=256|gap=3e-05|bl=0.1|tb=1.5                    1.0000                          True
 rto=5e-04|nack=2e-05|buf=256|gap=3e-05|bl=0.1|tb=2.0                    1.0000                          True
 rto=5e-04|nack=2e-05|buf=256|gap=3e-05|bl=0.2|tb=1.5                    1.0000                          True
 rto=5e-04|nack=2e-05|buf=512|gap=3e-05|bl=0.1|tb=1.5                    0.9000                          True
 rto=5e-04|nack=5e-05|buf=256|gap=3e-05|bl=0.1|tb=1.5                    0.9759                          True
```

## RQ2 E8 scaling (32/64/128 GPUs, synthetic Zipf)
```text
  G         cond  n_seeds  cct_mean_us        lo        hi  gate_mass
 32 capacity-bpr       20     202.3848  200.3514  204.3330     0.8276
 32      gw-gate       20     197.0326  195.8055  198.5513     0.8649
 32    gw-random       20     196.5113  195.1708  198.0521     0.7919
 32      gw-slot       20     291.3646  287.2680  295.8017     0.8725
 32     lossless       20     660.9640  645.8494  678.1120     1.0000
 32          mlt       20     502.2776  490.2998  515.2088     0.9532
 32   optireduce       20     995.0700  971.8042 1019.2200     0.6861
 32         trim       20     660.9648  645.8609  677.7822     1.0000
 64 capacity-bpr       20     255.2200  251.9889  258.8593     0.7602
 64      gw-gate       20     297.7843  295.1111  301.4170     0.7319
 64    gw-random       20     295.4804  292.9103  299.0205     0.6216
 64      gw-slot       20     494.5854  489.3812  501.3185     0.7485
 64     lossless       20    1179.5356 1159.4799 1204.8720     1.0000
 64          mlt       20    1053.7925 1037.2634 1076.3272     0.9606
 64   optireduce       20    1772.9311 1743.3467 1811.7051     0.4239
 64         trim       20    1179.5373 1159.4425 1204.7567     1.0000
128 capacity-bpr       20     211.8573  211.2772  212.2947     0.6999
128      gw-gate       20     487.4685  483.9261  491.6377     0.7771
128    gw-random       20     487.5468  484.1243  491.9529     0.7202
128      gw-slot       20     856.8635  851.0454  863.8587     0.8161
128     lossless       20    2176.7781 2153.8360 2202.5775     1.0000
128          mlt       20    1766.3384 1749.6094 1785.7808     0.9492
128   optireduce       20    3268.7985 3234.1359 3306.0672     0.5473
128         trim       20    2176.7781 2154.4826 2203.5185     1.0000
```

## RQ3 completion violations and overheads (nine mechanisms; Clopper-Pearson, Fisher exact vs naive)
```text
 p_dup  p_ack_loss        mechanism  violations  trials   rate  cp_lo  cp_hi  rule_of_three_upper  fisher_p_vs_naive  host_meta_writes  extra_reads  host_cpu_ops  atomic_ops  switch_bits
 0.001      0.0005       naive_fadd         923   10000 0.0923 0.0867 0.0981                  NaN                NaN               NaN          NaN           NaN         NaN          NaN
 0.001      0.0005        epoch_tag         320   10000 0.0320 0.0286 0.0356                  NaN             0.0000               NaN          NaN           NaN         NaN          NaN
 0.001      0.0005 read_before_retx         621   10000 0.0621 0.0574 0.0670                  NaN             0.0000               NaN          NaN           NaN         NaN          NaN
 0.001      0.0005   rc_no_failover         621   10000 0.0621 0.0574 0.0670                  NaN             0.0000               NaN          NaN           NaN         NaN          NaN
 0.001      0.0005      shift_fence         621   10000 0.0621 0.0574 0.0670                  NaN             0.0000               NaN          NaN           NaN         NaN          NaN
 0.001      0.0005       varuna_log           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000           64.0974       0.0621           NaN         NaN          NaN
 0.001      0.0005      host_bitmap           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN       64.0974         NaN          NaN
 0.001      0.0005          cas_uid           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN           NaN     64.0974          NaN
 0.001      0.0005    switch_bitmap           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN           NaN         NaN         64.0
 0.050      0.0200       naive_fadd        9895   10000 0.9895 0.9873 0.9914                  NaN                NaN               NaN          NaN           NaN         NaN          NaN
 0.050      0.0200        epoch_tag        7313   10000 0.7313 0.7225 0.7400                  NaN             0.0000               NaN          NaN           NaN         NaN          NaN
 0.050      0.0200 read_before_retx        9621   10000 0.9621 0.9582 0.9658                  NaN             0.0000               NaN          NaN           NaN         NaN          NaN
 0.050      0.0200   rc_no_failover        9621   10000 0.9621 0.9582 0.9658                  NaN             0.0000               NaN          NaN           NaN         NaN          NaN
 0.050      0.0200      shift_fence        9621   10000 0.9621 0.9582 0.9658                  NaN             0.0000               NaN          NaN           NaN         NaN          NaN
 0.050      0.0200       varuna_log           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000           68.5209       0.9621           NaN         NaN          NaN
 0.050      0.0200      host_bitmap           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN       68.5209         NaN          NaN
 0.050      0.0200          cas_uid           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN           NaN     68.5209          NaN
 0.050      0.0200    switch_bitmap           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN           NaN         NaN         64.0
 0.200      0.1000       naive_fadd       10000   10000 1.0000 0.9996 1.0000                  NaN                NaN               NaN          NaN           NaN         NaN          NaN
 0.200      0.1000        epoch_tag        9991   10000 0.9991 0.9983 0.9996                  NaN             0.0039               NaN          NaN           NaN         NaN          NaN
 0.200      0.1000 read_before_retx       10000   10000 1.0000 0.9996 1.0000                  NaN             1.0000               NaN          NaN           NaN         NaN          NaN
 0.200      0.1000   rc_no_failover       10000   10000 1.0000 0.9996 1.0000                  NaN             1.0000               NaN          NaN           NaN         NaN          NaN
 0.200      0.1000      shift_fence       10000   10000 1.0000 0.9996 1.0000                  NaN             1.0000               NaN          NaN           NaN         NaN          NaN
 0.200      0.1000       varuna_log           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000           83.9514       1.0000           NaN         NaN          NaN
 0.200      0.1000      host_bitmap           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN       83.9514         NaN          NaN
 0.200      0.1000          cas_uid           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN           NaN     83.9514          NaN
 0.200      0.1000    switch_bitmap           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN           NaN         NaN         64.0
 0.500      0.3000       naive_fadd       10000   10000 1.0000 0.9996 1.0000                  NaN                NaN               NaN          NaN           NaN         NaN          NaN
 0.500      0.3000        epoch_tag       10000   10000 1.0000 0.9996 1.0000                  NaN             1.0000               NaN          NaN           NaN         NaN          NaN
 0.500      0.3000 read_before_retx       10000   10000 1.0000 0.9996 1.0000                  NaN             1.0000               NaN          NaN           NaN         NaN          NaN
 0.500      0.3000   rc_no_failover       10000   10000 1.0000 0.9996 1.0000                  NaN             1.0000               NaN          NaN           NaN         NaN          NaN
 0.500      0.3000      shift_fence       10000   10000 1.0000 0.9996 1.0000                  NaN             1.0000               NaN          NaN           NaN         NaN          NaN
 0.500      0.3000       varuna_log           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000          123.5920       1.0000           NaN         NaN          NaN
 0.500      0.3000      host_bitmap           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN      123.5920         NaN          NaN
 0.500      0.3000          cas_uid           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN           NaN    123.5920          NaN
 0.500      0.3000    switch_bitmap           0   10000 0.0000 0.0000 0.0004               0.0003             0.0000               NaN          NaN           NaN         NaN         64.0
```

## RQ1 per-condition perplexity increase (paired bootstrap over windows)
```text
       policy  shed_frac  n_windows  ppl_increase_pct  ci_lo_pct  ci_hi_pct
         gate     0.0876        200            3.6621     3.4397     3.8815
         gate     0.1751        200            5.8873     5.5909     6.1812
         gate     0.2625        200           10.0467     9.6293    10.4610
         gate     0.3501        200           18.2273    17.5285    18.9575
         gate     0.4375        200           37.9865    36.7575    39.3806
         slot     0.1250        200            1.5851     1.4110     1.7584
         slot     0.1250        200            1.5851     1.4184     1.7544
         slot     0.2500        200            5.9650     5.6040     6.3046
         slot     0.3750        200           16.6167    15.9410    17.3421
         slot     0.5000        200           42.8186    41.4203    44.3004
       random     0.0875        200           10.1439     9.6390    10.6792
       random     0.1751        200           24.7955    23.7194    25.9516
       random     0.2625        200           48.1346    46.3295    50.0051
       random     0.3501        200           87.7951    84.8407    91.0532
       random     0.4375        200          163.0605   157.1378   168.9832
        ratio     0.0878        200            7.7873     7.4211     8.1584
        ratio     0.1753        200           17.1072    16.4395    17.8392
        ratio     0.2627        200           32.8050    31.5740    34.0255
        ratio     0.3503        200           59.0414    56.9792    61.2260
        ratio     0.4378        200          107.4164   103.5895   111.3338
          hot     0.0876        200           13.8310    13.0435    14.6405
          hot     0.1750        200           33.4573    31.3399    35.6339
          hot     0.2625        200           68.4066    63.4329    74.2248
          hot     0.3501        200          132.7650   122.3104   145.4392
          hot     0.4375        200          257.2361   238.3528   279.7015
   layer_late     0.0875        200           13.6812    13.1129    14.2994
   layer_late     0.1750        200           37.9242    36.5611    39.2354
   layer_late     0.2624        200           90.7068    87.6848    93.9288
   layer_late     0.3499        200          231.9685   223.8082   240.6164
   layer_late     0.4365        200          709.6302   680.3367   739.4716
  layer_early     0.0876        200            7.9599     7.4856     8.4361
  layer_early     0.1751        200           20.8820    19.7602    22.0845
  layer_early     0.2626        200           43.5129    41.8179    45.3040
  layer_early     0.3502        200          104.5917   100.7644   108.7181
  layer_early     0.4365        200          355.0420   342.4273   368.3257
       oracle     0.0876        200            3.8516     3.5415     4.1823
       oracle     0.1750        200            4.8112     4.4732     5.1977
       oracle     0.2625        200            7.7717     7.3563     8.2252
       oracle     0.3501        200           14.9893    14.4037    15.6090
       oracle     0.4375        200           30.8984    29.7746    32.1220
     capacity     0.1975        200          120.1356   107.4417   134.4528
     capacity     0.2714        200          257.0062   234.2140   282.7085
     capacity     0.3773        200          787.0252   730.3654   855.4612
     capacity     0.5463        200         4734.7537  4409.6877  5096.8999
capacity_rand     0.2010        200           92.1603    82.4886   102.2444
capacity_rand     0.2820        200          163.0465   147.3840   181.8945
capacity_rand     0.3963        200          398.8249   363.9405   441.6736
capacity_rand     0.5532        200         2324.5878  2115.5336  2564.1726
 capacity_bpr     0.2023        200           25.7345    23.0242    29.0772
 capacity_bpr     0.2846        200           48.5348    43.3038    54.3554
 capacity_bpr     0.4020        200          118.2856   106.5879   132.0114
 capacity_bpr     0.5589        200          477.4734   433.4547   525.4400
```

## RQ1 equal-shed-fraction comparisons (ratio < 1 means A degrades less than B)
```text
          family  target_shed    A             B  n_windows  mean_dnll  ppl_ratio_A_over_B  ratio_lo  ratio_hi  rank_biserial      p  p_holm
RQ1_confirmatory          0.1 gate        random        200    -0.0755              0.9273    0.9229    0.9319        -0.9997 0.0000  0.0000
RQ1_confirmatory          0.2 gate        random        200    -0.2022              0.8170    0.8093    0.8242        -1.0000 0.0000  0.0000
RQ1_confirmatory          0.3 gate        random        200    -0.3680              0.6921    0.6827    0.7011        -1.0000 0.0000  0.0000
RQ1_confirmatory          0.4 gate        random        200    -0.5669              0.5673    0.5577    0.5771        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.1 gate          slot        200     0.0264              1.0267    1.0245    1.0291         0.9867 0.0000  0.0000
 RQ1_exploratory          0.2 gate          slot        200     0.0271              1.0275    1.0248    1.0301         0.9680 0.0000  0.0000
 RQ1_exploratory          0.3 gate          slot        200     0.0302              1.0307    1.0269    1.0341         0.9259 0.0000  0.0000
 RQ1_exploratory          0.4 gate          slot        200     0.0614              1.0633    1.0579    1.0685         0.9837 0.0000  0.0000
 RQ1_exploratory          0.1 gate         ratio        200    -0.0476              0.9535    0.9502    0.9566        -0.9983 0.0000  0.0000
 RQ1_exploratory          0.2 gate         ratio        200    -0.1253              0.8823    0.8771    0.8872        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.3 gate         ratio        200    -0.2340              0.7914    0.7848    0.7977        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.4 gate         ratio        200    -0.3591              0.6983    0.6907    0.7061        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.1 gate           hot        200    -0.1131              0.8931    0.8860    0.8999        -0.9995 0.0000  0.0000
 RQ1_exploratory          0.2 gate           hot        200    -0.2868              0.7507    0.7359    0.7649        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.3 gate           hot        200    -0.5334              0.5866    0.5635    0.6078        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.4 gate           hot        200    -0.8338              0.4344    0.4122    0.4564        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.1 gate    layer_late        200    -0.1169              0.8897    0.8848    0.8944        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.2 gate    layer_late        200    -0.3460              0.7075    0.6995    0.7151        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.3 gate    layer_late        200    -0.7574              0.4689    0.4603    0.4768        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.4 gate    layer_late        200    -1.4600              0.2322    0.2258    0.2392        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.1 gate   layer_early        200    -0.0537              0.9478    0.9432    0.9525        -0.9882 0.0000  0.0000
 RQ1_exploratory          0.2 gate   layer_early        200    -0.1703              0.8434    0.8353    0.8509        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.3 gate   layer_early        200    -0.3862              0.6796    0.6707    0.6885        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.4 gate   layer_early        200    -0.9215              0.3979    0.3892    0.4063        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.1 gate        oracle        200    -0.0001              0.9999    0.9969    1.0030         0.0502 0.5378  0.5378
 RQ1_exploratory          0.2 gate        oracle        200     0.0133              1.0133    1.0099    1.0166         0.6247 0.0000  0.0000
 RQ1_exploratory          0.3 gate        oracle        200     0.0238              1.0241    1.0208    1.0276         0.8347 0.0000  0.0000
 RQ1_exploratory          0.4 gate        oracle        200     0.0420              1.0429    1.0376    1.0479         0.9068 0.0000  0.0000
 RQ1_exploratory          0.1 gate      capacity        200    -0.3606              0.6973    0.6748    0.7181        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.2 gate      capacity        200    -0.7373              0.4784    0.4484    0.5068        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.3 gate      capacity        200    -1.3920              0.2486    0.2304    0.2660        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.4 gate      capacity        200    -2.1547              0.1159    0.1078    0.1238        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.1 gate capacity_rand        200    -0.2860              0.7513    0.7307    0.7712        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.2 gate capacity_rand        200    -0.5817              0.5590    0.5287    0.5880        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.3 gate capacity_rand        200    -0.9415              0.3901    0.3642    0.4154        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.4 gate capacity_rand        200    -1.3883              0.2495    0.2311    0.2694        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.1 gate  capacity_bpr        200    -0.0742              0.9285    0.9163    0.9390        -0.9557 0.0000  0.0000
 RQ1_exploratory          0.2 gate  capacity_bpr        200    -0.1582              0.8537    0.8315    0.8727        -0.9876 0.0000  0.0000
 RQ1_exploratory          0.3 gate  capacity_bpr        200    -0.3196              0.7264    0.6976    0.7548        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.4 gate  capacity_bpr        200    -0.5184              0.5954    0.5616    0.6263        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.1 slot        random        200    -0.1018              0.9032    0.8986    0.9076        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.2 slot        random        200    -0.2293              0.7951    0.7881    0.8023        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.3 slot        random        200    -0.3982              0.6715    0.6631    0.6797        -1.0000 0.0000  0.0000
 RQ1_exploratory          0.4 slot        random        200    -0.6283              0.5335    0.5239    0.5425        -1.0000 0.0000  0.0000
```

## RQ1 omnibus Friedman test across policies
```text
 target_shed                                                                                     policies  friedman_chi2   p
         0.1 gate,slot,random,ratio,hot,layer_late,layer_early,oracle,capacity,capacity_rand,capacity_bpr      1766.8055 0.0
         0.2 gate,slot,random,ratio,hot,layer_late,layer_early,oracle,capacity,capacity_rand,capacity_bpr      1841.5409 0.0
         0.3 gate,slot,random,ratio,hot,layer_late,layer_early,oracle,capacity,capacity_rand,capacity_bpr      1884.4309 0.0
         0.4 gate,slot,random,ratio,hot,layer_late,layer_early,oracle,capacity,capacity_rand,capacity_bpr      1919.6891 0.0
```

## RQ1 tolerable shed fraction (largest shed with perplexity increase <= threshold)
```text
       policy threshold_ppl_increase  tolerable_shed_frac  censored  ci_lo  ci_hi
         gate                     1%               0.0239     False 0.0226 0.0256
         gate                     2%               0.0479     False 0.0451 0.0511
         slot                     1%               0.0789     False 0.0714 0.0880
         slot                     2%               0.1368     False 0.1319 0.1418
       random                     1%               0.0086     False 0.0082 0.0091
       random                     2%               0.0173     False 0.0165 0.0182
        ratio                     1%               0.0113     False 0.0107 0.0118
        ratio                     2%               0.0225     False 0.0216 0.0237
          hot                     1%               0.0063     False 0.0060 0.0067
          hot                     2%               0.0127     False 0.0120 0.0134
   layer_late                     1%               0.0064     False 0.0061 0.0067
   layer_late                     2%               0.0128     False 0.0122 0.0134
  layer_early                     1%               0.0110     False 0.0103 0.0116
  layer_early                     2%               0.0220     False 0.0208 0.0234
       oracle                     1%               0.0228     False 0.0211 0.0250
       oracle                     2%               0.0455     False 0.0422 0.0495
     capacity                     1%               0.0016     False 0.0015 0.0018
     capacity                     2%               0.0033     False 0.0029 0.0037
capacity_rand                     1%               0.0022     False 0.0020 0.0024
capacity_rand                     2%               0.0044     False 0.0039 0.0049
 capacity_bpr                     1%               0.0079     False 0.0070 0.0089
 capacity_bpr                     2%               0.0157     False 0.0139 0.0180
```

## RQ1 how much of the oracle's advantage over random does gate-aware shedding achieve?
```text
 target_shed  dnll_random  dnll_gate  dnll_oracle  share_of_oracle_benefit_achieved
         0.1       0.1144     0.0390       0.0391                            1.0016
         0.2       0.2704     0.0682       0.0549                            0.9384
         0.3       0.4945     0.1265       0.1026                            0.9392
         0.4       0.8226     0.2557       0.2137                            0.9310
```

## Power check (resampling pilot per-seed differences, Holm-like alpha=0.005); use real pilot with >=5 seeds
```text
 n_seeds  power_at_alpha_0_005  pilot_diffs
       6                   0.0           20
       8                   0.0           20
      10                   1.0           20
      12                   1.0           20
      15                   1.0           20
      20                   1.0           20
      30                   1.0           20
```

## p-value registry (all tests, per family)
```text
          family                                       test       p  p_holm     n
          RQ2_E2             gw-gate vs lossless [zipf=0.0] 0.00071 0.00283    20
          RQ2_E2             gw-gate vs taildrop [zipf=0.0] 0.00071 0.00354    20
          RQ2_E2                 gw-gate vs trim [zipf=0.0] 0.00071 0.00283    20
          RQ2_E2             gw-gate vs capacity [zipf=0.0] 0.00071 0.00354    20
          RQ2_E2        gw-gate vs capacity-rand [zipf=0.0] 0.00013 0.00080    20
          RQ2_E2         gw-gate vs capacity-bpr [zipf=0.0] 0.00071 0.00283    20
          RQ2_E2                  gw-gate vs mlt [zipf=0.0] 0.00071 0.00283    20
          RQ2_E2           gw-gate vs optireduce [zipf=0.0] 0.00071 0.00354    20
          RQ2_E2              gw-gate vs celeris [zipf=0.0] 0.00071 0.00354    20
          RQ2_E2              gw-gate vs gw-slot [zipf=0.0] 0.00000 0.00005    20
          RQ2_E2            gw-gate vs gw-random [zipf=0.0] 0.00085 0.00354    20
          RQ2_E2             gw-gate vs lossless [zipf=0.5] 0.00000 0.00003    20
          RQ2_E2             gw-gate vs taildrop [zipf=0.5] 0.00000 0.00005    20
          RQ2_E2                 gw-gate vs trim [zipf=0.5] 0.00000 0.00003    20
          RQ2_E2             gw-gate vs capacity [zipf=0.5] 0.00000 0.00005    20
          RQ2_E2        gw-gate vs capacity-rand [zipf=0.5] 0.00000 0.00005    20
          RQ2_E2         gw-gate vs capacity-bpr [zipf=0.5] 0.00000 0.00003    20
          RQ2_E2                  gw-gate vs mlt [zipf=0.5] 0.00000 0.00003    20
          RQ2_E2           gw-gate vs optireduce [zipf=0.5] 0.00000 0.00005    20
          RQ2_E2              gw-gate vs celeris [zipf=0.5] 0.00000 0.00005    20
          RQ2_E2              gw-gate vs gw-slot [zipf=0.5] 0.00000 0.00005    20
          RQ2_E2            gw-gate vs gw-random [zipf=0.5] 0.00000 0.00005    20
          RQ2_E2             gw-gate vs lossless [zipf=1.0] 0.00000 0.00003    20
          RQ2_E2             gw-gate vs taildrop [zipf=1.0] 0.00000 0.00005    20
          RQ2_E2                 gw-gate vs trim [zipf=1.0] 0.00000 0.00003    20
          RQ2_E2             gw-gate vs capacity [zipf=1.0] 0.00000 0.00005    20
          RQ2_E2        gw-gate vs capacity-rand [zipf=1.0] 0.00000 0.00005    20
          RQ2_E2         gw-gate vs capacity-bpr [zipf=1.0] 0.00000 0.00003    20
          RQ2_E2                  gw-gate vs mlt [zipf=1.0] 0.00000 0.00003    20
          RQ2_E2           gw-gate vs optireduce [zipf=1.0] 0.00000 0.00005    20
          RQ2_E2              gw-gate vs celeris [zipf=1.0] 0.00000 0.00005    20
          RQ2_E2              gw-gate vs gw-slot [zipf=1.0] 0.00000 0.00005    20
          RQ2_E2            gw-gate vs gw-random [zipf=1.0] 0.00000 0.00005    20
          RQ2_E2             gw-gate vs lossless [zipf=1.5] 0.00000 0.00003    20
          RQ2_E2             gw-gate vs taildrop [zipf=1.5] 0.00000 0.00005    20
          RQ2_E2                 gw-gate vs trim [zipf=1.5] 0.00000 0.00003    20
          RQ2_E2             gw-gate vs capacity [zipf=1.5] 0.00000 0.00005    20
          RQ2_E2        gw-gate vs capacity-rand [zipf=1.5] 0.00000 0.00005    20
          RQ2_E2         gw-gate vs capacity-bpr [zipf=1.5] 0.00000 0.00003    20
          RQ2_E2                  gw-gate vs mlt [zipf=1.5] 0.00000 0.00003    20
          RQ2_E2           gw-gate vs optireduce [zipf=1.5] 0.00000 0.00005    20
          RQ2_E2              gw-gate vs celeris [zipf=1.5] 0.00000 0.00005    20
          RQ2_E2              gw-gate vs gw-slot [zipf=1.5] 0.00000 0.00005    20
          RQ2_E2            gw-gate vs gw-random [zipf=1.5] 0.00000 0.00005    20
    RQ2_E2_trace              gw-gate vs lossless [zipf=-1] 0.00000 0.00001    20
    RQ2_E2_trace              gw-gate vs taildrop [zipf=-1] 0.00000 0.00001    20
    RQ2_E2_trace                  gw-gate vs trim [zipf=-1] 0.00000 0.00001    20
    RQ2_E2_trace              gw-gate vs capacity [zipf=-1] 0.00000 0.00001    20
    RQ2_E2_trace         gw-gate vs capacity-rand [zipf=-1] 0.00000 0.00001    20
    RQ2_E2_trace          gw-gate vs capacity-bpr [zipf=-1] 0.00000 0.00001    20
    RQ2_E2_trace                   gw-gate vs mlt [zipf=-1] 0.00000 0.00001    20
    RQ2_E2_trace            gw-gate vs optireduce [zipf=-1] 0.00000 0.00001    20
    RQ2_E2_trace               gw-gate vs celeris [zipf=-1] 0.00000 0.00001    20
    RQ2_E2_trace               gw-gate vs gw-slot [zipf=-1] 0.00000 0.00001    20
    RQ2_E2_trace             gw-gate vs gw-random [zipf=-1] 0.00000 0.00001    20
          RQ2_E3          gw-gate vs lossless [gray_p=0.01] 0.00000 0.00002    20
          RQ2_E3          gw-gate vs taildrop [gray_p=0.01] 0.00000 0.00005    20
          RQ2_E3              gw-gate vs trim [gray_p=0.01] 0.00000 0.00002    20
          RQ2_E3               gw-gate vs mlt [gray_p=0.01] 0.00000 0.00002    20
          RQ2_E3        gw-gate vs optireduce [gray_p=0.01] 0.00000 0.00005    20
          RQ2_E3           gw-gate vs celeris [gray_p=0.01] 0.00000 0.00005    20
          RQ2_E3              gw-gate vs reps [gray_p=0.01] 0.00000 0.00005    20
          RQ2_E3        gw-gate vs spraysense [gray_p=0.01] 0.00000 0.00005    20
          RQ2_E3      gw-gate vs linkguardian [gray_p=0.01] 0.03999 0.19995    20
          RQ2_E3            gw-gate vs varuna [gray_p=0.01] 0.03999 0.19995    20
          RQ2_E3             gw-gate vs shift [gray_p=0.01] 0.00000 0.00005    20
          RQ2_E3      gw-gate vs gw-gate-nofo [gray_p=0.01] 0.31731 0.95193    20
          RQ2_E3          gw-gate vs lossless [gray_p=0.02] 0.00000 0.00002    20
          RQ2_E3          gw-gate vs taildrop [gray_p=0.02] 0.00000 0.00005    20
          RQ2_E3              gw-gate vs trim [gray_p=0.02] 0.00000 0.00002    20
          RQ2_E3               gw-gate vs mlt [gray_p=0.02] 0.00000 0.00002    20
          RQ2_E3        gw-gate vs optireduce [gray_p=0.02] 0.00000 0.00005    20
          RQ2_E3           gw-gate vs celeris [gray_p=0.02] 0.00000 0.00005    20
          RQ2_E3              gw-gate vs reps [gray_p=0.02] 0.00639 0.04473    20
          RQ2_E3        gw-gate vs spraysense [gray_p=0.02] 0.00000 0.00005    20
          RQ2_E3      gw-gate vs linkguardian [gray_p=0.02] 0.86949 1.00000    20
          RQ2_E3            gw-gate vs varuna [gray_p=0.02] 0.86949 1.00000    20
          RQ2_E3             gw-gate vs shift [gray_p=0.02] 0.00271 0.02170    20
          RQ2_E3      gw-gate vs gw-gate-nofo [gray_p=0.02] 0.02771 0.16625    20
          RQ2_E3          gw-gate vs lossless [gray_p=0.05] 0.00000 0.00002    20
          RQ2_E3          gw-gate vs taildrop [gray_p=0.05] 0.00000 0.00005    20
          RQ2_E3              gw-gate vs trim [gray_p=0.05] 0.00000 0.00002    20
          RQ2_E3               gw-gate vs mlt [gray_p=0.05] 0.00000 0.00002    20
          RQ2_E3        gw-gate vs optireduce [gray_p=0.05] 0.00000 0.00005    20
          RQ2_E3           gw-gate vs celeris [gray_p=0.05] 0.00000 0.00005    20
          RQ2_E3              gw-gate vs reps [gray_p=0.05] 0.00000 0.00005    20
          RQ2_E3        gw-gate vs spraysense [gray_p=0.05] 0.00000 0.00005    20
          RQ2_E3      gw-gate vs linkguardian [gray_p=0.05] 0.00000 0.00005    20
          RQ2_E3            gw-gate vs varuna [gray_p=0.05] 0.00000 0.00005    20
          RQ2_E3             gw-gate vs shift [gray_p=0.05] 0.00000 0.00005    20
          RQ2_E3      gw-gate vs gw-gate-nofo [gray_p=0.05] 0.00000 0.00005    20
          RQ2_E7      gw-gate vs gw-gate-nofo [gray_p=0.05] 0.00000 0.00001    20
          RQ2_E7         gw-gate vs gw-random [gray_p=0.05] 0.64766 0.64766    20
          RQ2_E7    gw-gate vs gw-random-nofo [gray_p=0.05] 0.00000 0.00001    20
             RQ3        epoch_tag vs naive_fadd [dup=0.001] 0.00000     NaN 10000
             RQ3 read_before_retx vs naive_fadd [dup=0.001] 0.00000     NaN 10000
             RQ3   rc_no_failover vs naive_fadd [dup=0.001] 0.00000     NaN 10000
             RQ3      shift_fence vs naive_fadd [dup=0.001] 0.00000     NaN 10000
             RQ3       varuna_log vs naive_fadd [dup=0.001] 0.00000     NaN 10000
             RQ3      host_bitmap vs naive_fadd [dup=0.001] 0.00000     NaN 10000
             RQ3          cas_uid vs naive_fadd [dup=0.001] 0.00000     NaN 10000
             RQ3    switch_bitmap vs naive_fadd [dup=0.001] 0.00000     NaN 10000
             RQ3         epoch_tag vs naive_fadd [dup=0.05] 0.00000     NaN 10000
             RQ3  read_before_retx vs naive_fadd [dup=0.05] 0.00000     NaN 10000
             RQ3    rc_no_failover vs naive_fadd [dup=0.05] 0.00000     NaN 10000
             RQ3       shift_fence vs naive_fadd [dup=0.05] 0.00000     NaN 10000
             RQ3        varuna_log vs naive_fadd [dup=0.05] 0.00000     NaN 10000
             RQ3       host_bitmap vs naive_fadd [dup=0.05] 0.00000     NaN 10000
             RQ3           cas_uid vs naive_fadd [dup=0.05] 0.00000     NaN 10000
             RQ3     switch_bitmap vs naive_fadd [dup=0.05] 0.00000     NaN 10000
             RQ3          epoch_tag vs naive_fadd [dup=0.2] 0.00390     NaN 10000
             RQ3   read_before_retx vs naive_fadd [dup=0.2] 1.00000     NaN 10000
             RQ3     rc_no_failover vs naive_fadd [dup=0.2] 1.00000     NaN 10000
             RQ3        shift_fence vs naive_fadd [dup=0.2] 1.00000     NaN 10000
             RQ3         varuna_log vs naive_fadd [dup=0.2] 0.00000     NaN 10000
             RQ3        host_bitmap vs naive_fadd [dup=0.2] 0.00000     NaN 10000
             RQ3            cas_uid vs naive_fadd [dup=0.2] 0.00000     NaN 10000
             RQ3      switch_bitmap vs naive_fadd [dup=0.2] 0.00000     NaN 10000
             RQ3          epoch_tag vs naive_fadd [dup=0.5] 1.00000     NaN 10000
             RQ3   read_before_retx vs naive_fadd [dup=0.5] 1.00000     NaN 10000
             RQ3     rc_no_failover vs naive_fadd [dup=0.5] 1.00000     NaN 10000
             RQ3        shift_fence vs naive_fadd [dup=0.5] 1.00000     NaN 10000
             RQ3         varuna_log vs naive_fadd [dup=0.5] 0.00000     NaN 10000
             RQ3        host_bitmap vs naive_fadd [dup=0.5] 0.00000     NaN 10000
             RQ3            cas_uid vs naive_fadd [dup=0.5] 0.00000     NaN 10000
             RQ3      switch_bitmap vs naive_fadd [dup=0.5] 0.00000     NaN 10000
RQ1_confirmatory                   gate vs random @shed=0.1 0.00000 0.00000   200
RQ1_confirmatory                   gate vs random @shed=0.2 0.00000 0.00000   200
RQ1_confirmatory                   gate vs random @shed=0.3 0.00000 0.00000   200
RQ1_confirmatory                   gate vs random @shed=0.4 0.00000 0.00000   200
 RQ1_exploratory                     gate vs slot @shed=0.1 0.00000 0.00000   200
 RQ1_exploratory                     gate vs slot @shed=0.2 0.00000 0.00000   200
 RQ1_exploratory                     gate vs slot @shed=0.3 0.00000 0.00000   200
 RQ1_exploratory                     gate vs slot @shed=0.4 0.00000 0.00000   200
 RQ1_exploratory                    gate vs ratio @shed=0.1 0.00000 0.00000   200
 RQ1_exploratory                    gate vs ratio @shed=0.2 0.00000 0.00000   200
 RQ1_exploratory                    gate vs ratio @shed=0.3 0.00000 0.00000   200
 RQ1_exploratory                    gate vs ratio @shed=0.4 0.00000 0.00000   200
 RQ1_exploratory                      gate vs hot @shed=0.1 0.00000 0.00000   200
 RQ1_exploratory                      gate vs hot @shed=0.2 0.00000 0.00000   200
 RQ1_exploratory                      gate vs hot @shed=0.3 0.00000 0.00000   200
 RQ1_exploratory                      gate vs hot @shed=0.4 0.00000 0.00000   200
 RQ1_exploratory               gate vs layer_late @shed=0.1 0.00000 0.00000   200
 RQ1_exploratory               gate vs layer_late @shed=0.2 0.00000 0.00000   200
 RQ1_exploratory               gate vs layer_late @shed=0.3 0.00000 0.00000   200
 RQ1_exploratory               gate vs layer_late @shed=0.4 0.00000 0.00000   200
 RQ1_exploratory              gate vs layer_early @shed=0.1 0.00000 0.00000   200
 RQ1_exploratory              gate vs layer_early @shed=0.2 0.00000 0.00000   200
 RQ1_exploratory              gate vs layer_early @shed=0.3 0.00000 0.00000   200
 RQ1_exploratory              gate vs layer_early @shed=0.4 0.00000 0.00000   200
 RQ1_exploratory                   gate vs oracle @shed=0.1 0.53777 0.53777   200
 RQ1_exploratory                   gate vs oracle @shed=0.2 0.00000 0.00000   200
 RQ1_exploratory                   gate vs oracle @shed=0.3 0.00000 0.00000   200
 RQ1_exploratory                   gate vs oracle @shed=0.4 0.00000 0.00000   200
 RQ1_exploratory                 gate vs capacity @shed=0.1 0.00000 0.00000   200
 RQ1_exploratory                 gate vs capacity @shed=0.2 0.00000 0.00000   200
 RQ1_exploratory                 gate vs capacity @shed=0.3 0.00000 0.00000   200
 RQ1_exploratory                 gate vs capacity @shed=0.4 0.00000 0.00000   200
 RQ1_exploratory            gate vs capacity_rand @shed=0.1 0.00000 0.00000   200
 RQ1_exploratory            gate vs capacity_rand @shed=0.2 0.00000 0.00000   200
 RQ1_exploratory            gate vs capacity_rand @shed=0.3 0.00000 0.00000   200
 RQ1_exploratory            gate vs capacity_rand @shed=0.4 0.00000 0.00000   200
 RQ1_exploratory             gate vs capacity_bpr @shed=0.1 0.00000 0.00000   200
 RQ1_exploratory             gate vs capacity_bpr @shed=0.2 0.00000 0.00000   200
 RQ1_exploratory             gate vs capacity_bpr @shed=0.3 0.00000 0.00000   200
 RQ1_exploratory             gate vs capacity_bpr @shed=0.4 0.00000 0.00000   200
 RQ1_exploratory                   slot vs random @shed=0.1 0.00000 0.00000   200
 RQ1_exploratory                   slot vs random @shed=0.2 0.00000 0.00000   200
 RQ1_exploratory                   slot vs random @shed=0.3 0.00000 0.00000   200
 RQ1_exploratory                   slot vs random @shed=0.4 0.00000 0.00000   200
```
