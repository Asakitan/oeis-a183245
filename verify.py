"""Exact permanent of the original forbidden-band board by subset DP."""
def permanent(n):
    m=2*n+2
    d=[0]*(1<<m)
    d[0]=1
    for mask,k in enumerate(d):
        if not k: continue
        i=mask.bit_count()
        for j in range(m):
            if not mask>>j&1 and abs(j-i)>=n:
                d[mask|1<<j]+=k
    return d[-1]

if __name__=='__main__':
    values=[permanent(n) for n in range(1,7)]
    assert values==[9]+[25*4**(n-2)+4*3**(n-2) for n in range(2,7)]
    print('Six original-board permanents:',values)
