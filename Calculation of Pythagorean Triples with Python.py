import numpy as np
from math import sqrt

def PT(n):
    # %% Calculating all Pythagorean triples that can be the natural number n
    # format ShortG
    if n < 3:
        print('The number ' + str(n) + ' does not belong to any pythagorean triple!')
    else:
        if n % 2 == 0:
            Results = np.empty((0, 3))
            for m in range(3, n):  # 3:(n-1)
                Root = sqrt(n * n - m * m)
                if Root == int(Root):
                    if Root < m:
                        Results = np.vstack([Results, [Root, m, n]])
                    else:
                        Results = np.vstack([Results, [m, Root, n]])
            for m in range(n + 1, int(n * n / 4 + 1) + 1):  # (n+1):(n*n/4+1)
                Root = sqrt(m * m - n * n)
                if Root == int(Root):
                    if Root < n:
                        Results = np.vstack([Results, [Root, n, m]])
                    else:
                        Results = np.vstack([Results, [n, Root, m]])
        else:
            Results = np.empty((0, 3))
            for m in range(3, n):  # 3:(n-1)
                Root = sqrt(n * n - m * m)
                if Root == int(Root):
                    if Root < m:
                        Results = np.vstack([Results, [Root, m, n]])
                    else:
                        Results = np.vstack([Results, [m, Root, n]])
            for m in range(n + 1, int((n * n + 1) / 2) + 1):  # (n+1):((n*n+1)/2)
                Root = sqrt(m * m - n * n)
                if Root == int(Root):
                    if Root < n:
                        Results = np.vstack([Results, [Root, n, m]])
                    else:
                        Results = np.vstack([Results, [n, Root, m]])
        PT = np.unique(Results, axis=0)  # Delete duplicate rows
        return PT
